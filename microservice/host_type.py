import subprocess
import os

def define_host_type():
    if os.path.exists('/.dockerenv'):
        return 'container'
    
    try:
        with open('/proc/1/cgroup', 'r') as f:
            content = f.read()
            if 'docker' in content or 'podman' in content or 'lxc' in content:
                return 'container'
    except:
        pass
    
    if os.path.exists('/run/.containerenv') or os.path.exists('/.containerenv'):
        return 'container'
    
    try:
        with open('/proc/version', 'r') as f:
            if 'Microsoft' in f.read() or 'microsoft' in f.read():
                return 'wsl'
    except:
        pass
    
    if os.path.exists('/proc/sys/fs/binfmt_misc/WSLInterop'):
        return 'wsl'
    
    try:
        result = subprocess.run(
            ['systemd-detect-virt'],
            capture_output=True,
            text=True,
            timeout=5
        )
        virt = result.stdout.strip()

        if virt and virt != 'none' and virt != 'wsl':
            return 'virtual_machine'
    except:
        pass
    
    return 'physical_server'
