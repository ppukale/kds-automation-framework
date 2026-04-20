import subprocess
import json
import os
from utils.logger import get_logger

logger = get_logger(__name__)

COLLECTIONS_DIR = os.path.join(os.path.dirname(__file__), "collections")


class NewmanRunner:
    def __init__(self, collections_dir: str = None):
        self.collections_dir = collections_dir or COLLECTIONS_DIR

    def run_collection(
        self,
        collection_file: str,
        env_vars: dict = None,
        reporters: list = None,
    ) -> dict:
        collection_path = os.path.join(self.collections_dir, collection_file)
        if not os.path.exists(collection_path):
            raise FileNotFoundError(f"Collection not found: {collection_path}")

        cmd = [
            "newman", "run", collection_path,
            "--reporters", ",".join(reporters or ["cli", "json"]),
            "--reporter-json-export", "reports/newman_report.json",
        ]

        if env_vars:
            for key, value in env_vars.items():
                cmd.extend(["--env-var", f"{key}={value}"])

        logger.info(f"Running Newman: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode != 0:
            logger.error(f"Newman failed:\n{result.stderr}")
            raise RuntimeError(f"Newman collection failed: {result.stderr}")

        return self._extract_order_id("reports/newman_report.json")

    def _extract_order_id(self, report_path: str) -> dict:
        if not os.path.exists(report_path):
            return {}
        with open(report_path) as f:
            report = json.load(f)
        # Extract order_id from Newman response — adjust based on actual API response structure
        try:
            executions = report["run"]["executions"]
            for execution in executions:
                response_body = execution.get("response", {}).get("stream", {})
                if response_body:
                    body = json.loads(response_body.get("data", b"{}"))
                    if "order_id" in body:
                        return {"order_id": body["order_id"]}
        except (KeyError, json.JSONDecodeError):
            pass
        return {"order_id": None}
