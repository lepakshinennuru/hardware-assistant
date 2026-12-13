
from system_tools import (
    get_cpu_info,
    get_memory_info,
    get_disk_info,
    get_os_info,
    get_gpu_info
)


# Only these five hardware tools are allowed.
ALLOWED_TOOLS = {
    "get_cpu_info": get_cpu_info,
    "get_memory_info": get_memory_info,
    "get_disk_info": get_disk_info,
    "get_os_info": get_os_info,
    "get_gpu_info": get_gpu_info
}


def execute_hardware_tool(tool_name):
    """
    Execute only an approved, read-only hardware function.
    """

    if tool_name not in ALLOWED_TOOLS:
        return {
            "error": "This hardware tool is not allowed."
        }

    try:
        result = ALLOWED_TOOLS[tool_name]()

        return {
            "success": True,
            "tool": tool_name,
            "data": result
        }

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }
