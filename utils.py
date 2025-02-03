import uuid
import requests
import logging
from typing import Optional, Tuple

logger = logging.getLogger(__name__)


def generate_correlation_id() -> str:
    """Generate a unique correlation ID"""
    return str(uuid.uuid1())


def get_ip_country(ip_address: str) -> Tuple[str, Optional[str]]:
    """
    Get country information for IP address
    Returns: Tuple of (country_name, country_code)
    """
    try:
        response = requests.get(f"https://ipwhois.app/json/{ip_address}")
        response.raise_for_status()
        data = response.json()

        if data.get("success") is True:
            country_name = data.get("country", "Unknown")
            country_code = data.get("country_code", "")
            emoji = ''.join(chr(127397 + ord(char))
                            for char in country_code.upper())
            return f"{country_name} {emoji}", country_code

    except Exception as e:
        logger.error(f"Error getting IP country: {str(e)}")

    return "Unknown", None


def send_verification_email(email: str) -> bool:
    """
    Send verification email to user
    Returns: True if email was sent successfully
    """
    try:
        # Here would be the actual email sending logic
        # For now, we just log it
        logger.info(f"Verification email sent to {email}")
        return True
    except Exception as e:
        logger.error(f"Error sending verification email: {str(e)}")
        return False


def validate_email(email: str) -> bool:
    """Validate email format"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_password(password: str) -> bool:
    """
    Validate password strength
    Returns: True if password meets requirements
    """
    if len(password) < 8:
        return False

    # Check for at least one number
    if not any(char.isdigit() for char in password):
        return False

    # Check for at least one uppercase letter
    if not any(char.isupper() for char in password):
        return False

    # Check for at least one lowercase letter
    if not any(char.islower() for char in password):
        return False

    return True


def sanitize_input(text: str) -> str:
    """Sanitize user input to prevent XSS"""
    import html
    return html.escape(text.strip())


def format_error_response(message: str, correlation_id: Optional[str] = None) -> dict:
    """Format error response"""
    response = {'error': message}
    if correlation_id:
        response['correlation_id'] = correlation_id
    return response
