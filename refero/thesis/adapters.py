from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from allauth.utils import generate_unique_username


class AutoSignupSocialAccountAdapter(DefaultSocialAccountAdapter):
    """Automatically creates/logs in users coming from social providers.

    - If the provider (e.g. Google) supplies an email, we allow auto-signup
      without sending the user through the extra signup form.
    - If a username is required but not provided by the provider, we
      auto-generate one from the email prefix (before the @) and fall back
      to the provider UID when needed.

    This keeps the rest of the authentication logic untouched while
    preventing the redirect to the manual signup page for Google logins.
    """

    def is_auto_signup_allowed(self, request, sociallogin):
        # Keep allauth's default checks, but allow auto-signup as long as
        # we have at least one email address from the provider.
        auto_signup = super().is_auto_signup_allowed(request, sociallogin)
        has_email = bool(sociallogin.email_addresses)
        return auto_signup and has_email

    def populate_user(self, request, sociallogin, data):
        user = super().populate_user(request, sociallogin, data)

        # Ensure we always have a username, generating it from the email
        # prefix if the provider did not give one.
        if not getattr(user, "username", None):
            email = data.get("email") or getattr(user, "email", "")
            if email:
                base_username = email.split("@", 1)[0]
            else:
                # Fallback to provider-specific UID if email is missing
                base_username = sociallogin.account.uid

            user.username = generate_unique_username([base_username])

        return user
