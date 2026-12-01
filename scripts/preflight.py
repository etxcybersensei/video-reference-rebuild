#!/usr/bin/env python3
"""Read-only portable video tool discovery; no npx, installers or credential reads."""
import argparse
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys


def executable(name, project):
    override = os.environ.get(name.upper() + '_BIN')
    if override:
        p = Path(override).expanduser()
        return str(p.resolve()) if p.is_file() and os.access(p, os.X_OK) else None
    suffix = '.cmd' if os.name == 'nt' else ''
    local = project / 'node_modules' / '.bin' / (name + suffix)
    return str(local) if local.is_file() else shutil.which(name)


def run(argv, cwd):
    env = dict(os.environ, HYPERFRAMES_NO_UPDATE_CHECK='1',
               HYPERFRAMES_NO_TELEMETRY='1', DO_NOT_TRACK='1')
    try:
        p = subprocess.run(argv, cwd=cwd, env=env, capture_output=True,
                           text=True, timeout=25)
        # Do not retain stderr: third-party tools may echo project configuration.
        return {'ok': p.returncode == 0, 'exit_code': p.returncode,
                'stdout': p.stdout}
    except (OSError, subprocess.TimeoutExpired) as e:
        return {'ok': False, 'error': type(e).__name__, 'stdout': ''}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, required=True)
    a = parser.parse_args()
    project = a.project.expanduser().resolve()
    if not project.is_dir():
        parser.error('--project must be an existing directory')
    tools = {}
    help_text = ''
    for name in ('node', 'ffmpeg', 'ffprobe', 'hyperframes'):
        path = executable(name, project)
        row = {'path': path, 'ok': False}
        if path:
            r = run([path, '-version' if name in ('ffmpeg', 'ffprobe') else '--version'], project)
            row.update({k: v for k, v in r.items() if k != 'stdout'})
            row['version'] = r['stdout'].splitlines()[0][:160] if r['stdout'] else None
            if name == 'hyperframes' and row['ok']:
                h = run([path, 'render', '--help'], project)
                row['render_help_ok'] = h['ok']
                help_text = h['stdout']
        tools[name] = row
    browser = os.environ.get('HYPERFRAMES_BROWSER_PATH')
    browser = browser or next((shutil.which(n) for n in
                              ('chromium', 'chromium-browser', 'google-chrome', 'chrome')
                              if shutil.which(n)), None)
    browser_valid = bool(browser and Path(browser).is_file() and os.access(browser, os.X_OK))
    memory = {}
    for name in ('memory.max', 'memory.current'):
        p = Path('/sys/fs/cgroup') / name
        if p.is_file():
            value = p.read_text().strip()
            memory[name] = value if value == 'max' else int(value)
    p = Path('/proc/meminfo')
    if p.is_file():
        for line in p.read_text().splitlines():
            if line.startswith('MemAvailable:'):
                memory['host_available_bytes'] = int(line.split()[1]) * 1024
    gsap = None
    if tools['node']['ok']:
        r = run([tools['node']['path'], '-e',
                 "process.stdout.write(require.resolve('gsap', {paths:[process.cwd()]}))"], project)
        gsap = r['stdout'].strip() if r['ok'] else None
    missing = [k for k, v in tools.items() if not v['ok']]
    result = {
        'schema': 1, 'project': str(project), 'os': platform.system(),
        'python': platform.python_version(), 'tools': tools,
        'browser': {'path': browser, 'executable_found': browser_valid,
                    'note': 'CLI-managed browsers may exist; launch remains untested'},
        'gsap_resolved_from_project': gsap,
        'render_flags_found': [f for f in ('--workers', '--low-memory-mode', '--no-browser-gpu')
                               if f in help_text],
        'memory': memory, 'disk_free_bytes': shutil.disk_usage(project).free,
        'missing_or_failed_executables': missing,
        'status': 'discovered' if not missing else 'needs-setup',
        'render_smoke': 'not-run',
        'compatibility': 'unverified; render/seek/audio smoke required',
        'installs_performed': False
    }
    print(json.dumps(result, indent=2))
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main())
