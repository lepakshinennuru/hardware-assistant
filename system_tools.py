
import platform
import subprocess
import psutil
import shutil


def run_command(command):
    """Run an approved read-only Linux command."""
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10,
            check=False
        )

        if result.returncode == 0:
            return result.stdout.strip()

        return result.stderr.strip() or "Information unavailable."

    except FileNotFoundError:
        return f"Command not found: {command[0]}"

    except subprocess.TimeoutExpired:
        return "Command timed out."


def get_cpu_info():
    """Collect CPU information."""
    cpu_details = run_command(["lscpu"])

    cpu_model = "Not available"

    for line in cpu_details.splitlines():
        if line.startswith("Model name:"):
            cpu_model = line.split(":", 1)[1].strip()
            break

    return {
        "processor": cpu_model,
        "architecture": platform.machine(),
        "logical_cores": psutil.cpu_count(logical=True),
        "physical_cores": psutil.cpu_count(logical=False),
        "cpu_usage_percent": psutil.cpu_percent(interval=1),
        "details": cpu_details
    }


def get_memory_info():
    """Collect RAM information."""
    memory = psutil.virtual_memory()

    return {
        "total_gb": round(memory.total / (1024 ** 3), 2),
        "available_gb": round(memory.available / (1024 ** 3), 2),
        "used_percent": memory.percent
    }


def get_disk_info():
    """Collect disk and partition information."""
    return {
        "block_devices": run_command([
            "lsblk",
            "-o",
            "NAME,SIZE,TYPE,FSTYPE,MOUNTPOINT"
        ])
    }


def get_os_info():
    """Collect operating system information."""
    return {
        "system": platform.system(),
        "release": platform.release(),
        "version": platform.version()
    }


def get_gpu_info():
    """Collect available PCI device information."""
    if shutil.which("lspci"):
        return run_command(["lspci"])

    return "lspci is not installed."


def get_all_hardware_info():
    """Collect all available hardware information."""
    return {
        "cpu": get_cpu_info(),
        "memory": get_memory_info(),
        "disk": get_disk_info(),
        "operating_system": get_os_info(),
        "gpu": get_gpu_info()
    }
