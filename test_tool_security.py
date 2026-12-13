
from hardware_tools import execute_hardware_tool


def test_cpu_tool_is_allowed():

    result = execute_hardware_tool("get_cpu_info")

    assert result["success"] is True
    assert result["tool"] == "get_cpu_info"


def test_unknown_tool_is_rejected():

    result = execute_hardware_tool("delete_files")

    assert "error" in result


def test_terminal_command_is_rejected():

    result = execute_hardware_tool("run_terminal_command")

    assert "error" in result


def test_unapproved_function_is_rejected():

    result = execute_hardware_tool("__import__")

    assert "error" in result
