import os
from django.utils.log import DEFAULT_LOGGING

# Базовая настройка
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,

    # === Фильтры ===
    'filters': {
        'require_debug_true': {
            '()': 'django.utils.log.RequireDebugTrue',
        },
        'require_debug_false': {
            '()': 'django.utils.log.RequireDebugFalse',
        },
    },

    # === Форматтеры ===
    'formatters': {
        # Для консоли: базовый формат (DEBUG и выше)
        'verbose_console': {
            'format': '%(asctime)s [%(levelname)s] %(message)s',
        },
        # Для WARNING и выше в консоли — с путем
        'warning_console': {
            'format': '%(asctime)s [%(levelname)s] %(pathname)s — %(message)s',
        },
        # Для ERROR и CRITICAL в консоли — с путем и стэком
        'error_console': {
            'format': '%(asctime)s [%(levelname)s] %(pathname)s — %(message)s\n%(exc_info)s',
        },
        # Для файла general.log
        'general_file': {
            'format': '%(asctime)s [%(levelname)s] [%(module)s] %(message)s',
        },
        # Для файла errors.log и писем
        'error_file': {
            'format': '%(asctime)s [%(levelname)s] %(pathname)s — %(message)s\n%(exc_info)s',
        },
        # Для security.log
        'security_file': {
            'format': '%(asctime)s [%(levelname)s] [%(module)s] %(message)s',
        },
        # Для писем (без стэка)
        'mail_format': {
            'format': '%(asctime)s [%(levelname)s] %(pathname)s — %(message)s',
        },
    },

    # === Обработчики ===
    'handlers': {
        # Консоль
        'console': {
            'level': 'DEBUG',
            'filters': ['require_debug_true'],
            'class': 'logging.StreamHandler',
            'formatter': 'verbose_console',
        },
        # Файл general.log (INFO и выше, при DEBUG=False)
        'general_file': {
            'level': 'INFO',
            'filters': ['require_debug_false'],
            'class': 'logging.FileHandler',
            'filename': os.path.join(BASE_DIR, 'logs', 'general.log'),
            'formatter': 'general_file',
        },
        # Файл errors.log (ERROR и выше)
        'errors_file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': os.path.join(BASE_DIR, 'logs', 'errors.log'),
            'formatter': 'error_file',
        },
        # Файл security.log (всегда)
        'security_file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': os.path.join(BASE_DIR, 'logs', 'security.log'),
            'formatter': 'security_file',
        },
        # Отправка почты (только при DEBUG=False)
        'mail_admins': {
            'level': 'ERROR',
            'filters': ['require_debug_false'],
            'class': 'django.utils.log.AdminEmailHandler',
            'formatter': 'mail_format',
        },
    },

    # === Логгеры ===
    'loggers': {
        # Основной логгер Django
        'django': {
            'handlers': ['console', 'general_file'],
            'level': 'DEBUG',
            'propagate': True,
        },

        # Ошибки запросов, сервера, шаблонов и базы
        'django.request': {
            'handlers': ['errors_file', 'mail_admins'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.server': {
            'handlers': ['errors_file', 'mail_admins'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.template': {
            'handlers': ['errors_file'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.db.backends': {
            'handlers': ['errors_file'],
            'level': 'ERROR',
            'propagate': False,
        },

        # Логгер безопасности
        'django.security': {
            'handlers': ['security_file'],
            'level': 'INFO',
            'propagate': False,
        },
    }
}