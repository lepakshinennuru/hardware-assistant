
def format_cpu_info(cpu):
    return (
        f"Processor: {cpu['processor']}\n"
        f"Architecture: {cpu['architecture']}\n"
        f"Physical CPU cores: {cpu['physical_cores']}\n"
        f"Logical CPU cores: {cpu['logical_cores']}\n"
        f"Current CPU usage: {cpu['cpu_usage_percent']}%"
    )


def format_memory_info(memory):
    return (
        f"Total RAM available to Linux: {memory['total_gb']} GB\n"
        f"Currently available RAM: {memory['available_gb']} GB\n"
        f"Memory usage: {memory['used_percent']}%"
    )


def format_disk_info(disk):
    return disk["block_devices"]


def format_os_info(os_info):
    return (
        f"Operating system: {os_info['system']}\n"
        f"Kernel release: {os_info['release']}\n"
        f"System version: {os_info['version']}"
    )


def format_hardware_info(hardware):
    return f"""
===== HARDWARE SUMMARY =====

CPU INFORMATION:
{format_cpu_info(hardware['cpu'])}

MEMORY INFORMATION:
{format_memory_info(hardware['memory'])}

DISK INFORMATION:
{format_disk_info(hardware['disk'])}

OPERATING SYSTEM:
{format_os_info(hardware['operating_system'])}

GPU / PCI DEVICES:
{hardware['gpu']}

NOTE:
This information was collected from the current Linux environment.
If running inside WSL2, some hardware values represent virtualized
resources rather than the complete physical laptop hardware.
"""
