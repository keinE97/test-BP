class OnboardingException(Exception):
    """Excepción base del proceso de onboarding."""
    pass


class InvalidClientDataException(OnboardingException):
    """Datos del cliente inválidos o incompletos."""
    pass


class IdentityVerificationException(OnboardingException):
    """Error durante la verificación de identidad."""
    pass


class RiskVerificationException(OnboardingException):
    """Error durante la verificación de riesgo."""
    pass


class DocumentationException(OnboardingException):
    """Error durante la preparación de documentos."""
    pass


class AmbiguousResultException(OnboardingException):
    """Resultado ambiguo o inconsistente."""
    pass

class LLMConfigurationException(OnboardingException):
    """Configuración inválida del proveedor LLM."""
    pass


class LLMExecutionException(OnboardingException):
    """Error durante la ejecución del LLM."""
    pass