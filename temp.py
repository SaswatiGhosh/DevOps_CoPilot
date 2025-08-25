
import os
from pathlib import Path

project_name= "DevOps_CoPilot_MCP"
list_of_files=[
    f"{project_name}/__init__.py",
    f"{project_name}/devops_copilot/__init__.py",
    f"{project_name}/devops_copilot/main.py",  
    f"{project_name}/devops_copilot/router.py ",
    f"{project_name}/devops_copilot/runner.py",
    f"{project_name}/devops_copilot/response.py",
    f"{project_name}/devops_copilot/tools/__init__.py",
    f"{project_name}/devops_copilot/tools/aws.py",
    f"{project_name}/devops_copilot/tools/github.py",
    f"{project_name}/devops_copilot/tools/docker.py",
    f"{project_name}/devops_copilot/tools/common.py",
    f"{project_name}/devops_copilot/tools/__init__.py",
    f"{project_name}/devops_copilot/mcp/protocol.py",
    f"{project_name}/devops_copilot/mcp/server.py",
    f"{project_name}/devops_copilot/mcp/__init__.py",
    f"{project_name}/devops_copilot/utils/cli.py",
    f"{project_name}/devops_copilot/utils/__init__.py",
    f"{project_name}/devops_copilot/utils/config.py",
    f"{project_name}/devops_copilot/mcp/server.py",
    f"{project_name}/tests/__init__.py",
    f"{project_name}/tests/test_router.py",
    f"{project_name}/tests/test_tools.py",
    f"{project_name}/tests/test_runner",
    f"{project_name}/tests/fixtures",
    f"{project_name}/examples/deploy_staging.txt",
    f"{project_name}/examples/get_logs.txt",
    f"{project_name}/examples/trigger_workflow.txt",
    "requirements.txt",
    "pyproject.toml",
    "README.md",
    "setup.py "

]

for filepath in list_of_files:
    filepath=Path(filepath)
    filedir, filename= os.path.split(filepath)
    print(filedir, filename)
    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath)==0):
        with open(filepath, "w") as f :
            pass
    else:
        print(f"{filename} already exists")