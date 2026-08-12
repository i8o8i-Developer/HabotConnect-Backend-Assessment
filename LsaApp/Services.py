# External Integration Services Engine Layer
import logging
import requests

# Initialize System Logger Instance For Integration Service
logger = logging.getLogger(__name__)

# External Mock Payment Gateway Communication Service Class
class ExternalPaymentGatewayService:
    # Target Endpoint Address For Third-Party Gateway API
    MOCK_GATEWAY_URL = "https://httpbin.org/post"

    @classmethod
    def ProcessPaymentTransaction(cls, booking_id, amount, currency="USD"):
        # Process External Payment Transaction Request Dispatch
        logger.info(f"Initiating Third Party Payment Process For Booking Identifier: {booking_id}")
        payload = {
            "BookingId": booking_id,
            "Amount": str(amount),
            "Currency": currency,
            "ServiceAction": "ChargeParentAccount"
        }
        headers = {
            "Content-Type": "application/json",
            "User-Agent": "HabotConnect-Backend-Engine/1.0"
        }

        try:
            # Execute HTTP POST Network Request To Remote Gateway Endpoint
            response = requests.post(
                cls.MOCK_GATEWAY_URL,
                json=payload,
                headers=headers,
                timeout=5.0
            )
            response.raise_for_status()
            logger.info(f"External Payment Gateway Network Dispatch Successful For Booking #{booking_id}")
            return {
                "Success": True,
                "Status": "SUCCESS",
                "TransactionId": f"TXN-HABOT-{booking_id}-MOCK",
                "Message": "Payment Transaction Dispatched Successfully To External Gateway"
            }
        except requests.exceptions.Timeout as TimeoutError:
            logger.error(f"External Payment Gateway Timeout Exception Encountered For Booking #{booking_id}: {TimeoutError}")
            return {
                "Success": False,
                "Status": "FAILURE",
                "TransactionId": "",
                "Message": "External Gateway Request Connection Timeout Exception Encountered"
            }
        except requests.exceptions.RequestException as NetworkError:
            logger.error(f"External Payment Gateway Network Exception Encountered For Booking #{booking_id}: {NetworkError}")
            return {
                "Success": False,
                "Status": "FAILURE",
                "TransactionId": "",
                "Message": "External Gateway Network Connection Failure Exception Encountered"
            }
