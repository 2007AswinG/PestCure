"""
Roboflow Cloud Workflow inference for PESTCURE
"""

import os
import base64
import logging
import time

import requests

from app.config import settings


logger = logging.getLogger(__name__)


class PestDetector:
    """
    PESTCURE pest detector using Roboflow Cloud Workflow.
    """

    def __init__(self):
        self.api_key = settings.ROBOFLOW_API_KEY
        self.api_url = settings.ROBOFLOW_API_URL
        self.workspace = settings.ROBOFLOW_WORKSPACE
        self.workflow_id = settings.ROBOFLOW_WORKFLOW_ID

        if not self.api_key:
            raise ValueError(
                "ROBOFLOW_API_KEY is not configured in .env"
            )

        self.url = (
            f"{self.api_url}/"
            f"{self.workspace}/"
            f"workflows/"
            f"{self.workflow_id}"
        )

        logger.info(
            "PESTCURE Roboflow detector initialized"
        )

        logger.info(
            f"Workflow URL: {self.url}"
        )

    def predict(self, image_path: str):
        """
        Run pest detection using the Roboflow Workflow.
        """

        try:
            # ==================================================
            # 1. Check image
            # ==================================================

            if not os.path.exists(image_path):
                raise FileNotFoundError(
                    f"Image not found: {image_path}"
                )

            # ==================================================
            # 2. Read image
            # ==================================================

            with open(image_path, "rb") as image_file:
                image_bytes = image_file.read()

            if not image_bytes:
                raise ValueError(
                    "Image file is empty"
                )

            logger.info(
                f"Image size: {len(image_bytes)} bytes"
            )

            # ==================================================
            # 3. Convert image to Base64
            # ==================================================

            image_base64 = base64.b64encode(
                image_bytes
            ).decode("utf-8")

            # ==================================================
            # 4. Create request
            # ==================================================

            payload = {
                "api_key": self.api_key,
                "inputs": {
                    "image": {
                        "type": "base64",
                        "value": image_base64
                    }
                }
            }

            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "Mozilla/5.0 PESTCURE/1.0"
            }

            # ==================================================
            # 5. Send request
            # ==================================================

            logger.info(
                "Sending image to Roboflow..."
            )

            session = requests.Session()

            # Do not inherit any proxy configuration.
            session.trust_env = False

            response = None
            last_error = None

            # Try up to 3 times
            for attempt in range(1, 4):

                try:

                    logger.info(
                        f"Roboflow request attempt "
                        f"{attempt}/3"
                    )

                    response = session.post(
                        self.url,
                        json=payload,
                        headers=headers,
                        timeout=(20, 120)
                    )

                    break

                except requests.exceptions.ConnectionError as e:

                    last_error = e

                    logger.warning(
                        f"Connection attempt "
                        f"{attempt} failed: {e}"
                    )

                    if attempt < 3:
                        time.sleep(2)

            # If all attempts failed
            if response is None:

                raise requests.exceptions.ConnectionError(
                    f"Could not connect to Roboflow after "
                    f"3 attempts: {last_error}"
                )

            logger.info(
                f"Roboflow HTTP status: "
                f"{response.status_code}"
            )

            # ==================================================
            # 6. Handle HTTP errors
            # ==================================================

            if response.status_code != 200:

                logger.error(
                    "Roboflow returned an error: "
                    f"{response.text}"
                )

                return {
                    "success": False,
                    "error": (
                        f"Roboflow returned HTTP "
                        f"{response.status_code}: "
                        f"{response.text}"
                    ),
                    "detections": []
                }

            # ==================================================
            # 7. Parse JSON
            # ==================================================

            try:
                result = response.json()

            except ValueError:

                return {
                    "success": False,
                    "error": (
                        "Roboflow returned invalid JSON"
                    ),
                    "detections": []
                }

            # ==================================================
            # 8. Extract outputs
            # ==================================================

            outputs = result.get(
                "outputs",
                []
            )

            if not outputs:

                logger.warning(
                    "Roboflow returned no outputs"
                )

                return {
                    "success": False,
                    "message": (
                        "Roboflow returned no outputs."
                    ),
                    "detections": []
                }

            # ==================================================
            # 9. Extract predictions
            # ==================================================

            first_output = outputs[0]

            predictions_container = (
                first_output.get(
                    "predictions",
                    {}
                )
            )

            predictions = (
                predictions_container.get(
                    "predictions",
                    []
                )
            )

            if not predictions:

                logger.info(
                    "No pest detected."
                )

                return {
                    "success": False,
                    "message": (
                        "No object detected in image."
                    ),
                    "detections": []
                }

            # ==================================================
            # 10. Convert predictions
            # ==================================================

            detections = []

            for prediction in predictions:

                class_id = prediction.get(
                    "class_id"
                )

                species = prediction.get(
                    "class",
                    "unknown"
                )

                confidence = float(
                    prediction.get(
                        "confidence",
                        0
                    )
                )

                x = float(
                    prediction.get(
                        "x",
                        0
                    )
                )

                y = float(
                    prediction.get(
                        "y",
                        0
                    )
                )

                width = float(
                    prediction.get(
                        "width",
                        0
                    )
                )

                height = float(
                    prediction.get(
                        "height",
                        0
                    )
                )

                # Roboflow:
                # x/y = center
                #
                # Convert to:
                # x1, y1, x2, y2

                x1 = x - width / 2
                y1 = y - height / 2
                x2 = x + width / 2
                y2 = y + height / 2

                detections.append(
                    {
                        "class_id": class_id,
                        "confidence": confidence,
                        "bbox": [
                            x1,
                            y1,
                            x2,
                            y2
                        ],
                        "species": species
                    }
                )

            # ==================================================
            # 11. Best detection
            # ==================================================

            best_detection = max(
                detections,
                key=lambda item: item["confidence"]
            )

            logger.info(
                "Best detection: "
                f"{best_detection['species']} "
                f"("
                f"{best_detection['confidence']:.3f}"
                f")"
            )

            # ==================================================
            # 12. Return PESTCURE format
            # ==================================================

            return {
                "success": True,
                "detection": best_detection,
                "all_detections": detections
            }

        # ======================================================
        # Connection error
        # ======================================================

        except requests.exceptions.ConnectionError as e:

            logger.exception(
                "Roboflow connection error"
            )

            return {
                "success": False,
                "error": (
                    "Could not connect to Roboflow: "
                    f"{str(e)}"
                ),
                "detections": []
            }

        # ======================================================
        # Timeout
        # ======================================================

        except requests.exceptions.Timeout as e:

            logger.exception(
                "Roboflow timeout"
            )

            return {
                "success": False,
                "error": (
                    "Roboflow request timed out: "
                    f"{str(e)}"
                ),
                "detections": []
            }

        # ======================================================
        # Other error
        # ======================================================

        except Exception as e:

            logger.exception(
                "Pest inference error"
            )

            return {
                "success": False,
                "error": str(e),
                "detections": []
            }


# ============================================================
# Global detector
# ============================================================

_detector = None


def get_detector():
    """
    Return the global PestDetector instance.
    """

    global _detector

    if _detector is None:
        _detector = PestDetector()

    return _detector


# ============================================================
# FastAPI wrapper
# ============================================================

async def predict_pest(image_path: str):
    """
    Async wrapper used by FastAPI.
    """

    detector = get_detector()

    return detector.predict(image_path) 
