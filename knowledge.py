FAQ = {
    "reset_password":"Go to Settings > Security > Click on 'Reset Password'.",
    "refund":"Refunds are processed within 5-7 business days.",
    "how to create account":"Click on the Sign Up button, enter your email create a password, and verify your email to activate your account.",
    "change email address": "You can change your email from profile > Account Settings > Email. Email verification may be required.",
    "cancel subscription": "You can cancel your subscription anytime from Account > Subscription. Access remains active until the billing cycle ends."
}

def get_knowledge(user_message: str):
    for key in FAQ:
        if key in user_message.lower():
            return FAQ[key]
    return None
