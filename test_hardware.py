from hardware_tools import execute_hardware_tool

print("===== HARDWARE TOOLS TEST =====")

tools = [
    "get_cpu_info",
    "get_memory_info",
    "get_disk_info",
    "get_os_info",
    "get_gpu_info"
]

for tool in tools:
    print(f"\nTesting: {tool}")

    result = execute_hardware_tool(tool)

    print(result)