"""
API Configuration Module

Handles API key loading, configuration management, and LLM provider initialization.
"""

import os
from enum import Enum
from typing import Dict, Any, Optional
import yaml


class APIProvider(Enum):
    """Enumeration of supported LLM providers."""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"


def load_api_keys(file_path: str = "api_keys.txt") -> Dict[str, str]:
    """
    Load API keys from a text file.

    Args:
        file_path: Path to the API keys file (default: "api_keys.txt")

    Returns:
        Dictionary mapping key names to key values

    Raises:
        FileNotFoundError: If the API keys file doesn't exist
        ValueError: If the file format is invalid

    Example:
        >>> keys = load_api_keys()
        >>> openai_key = keys.get('OPENAI_API_KEY')
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"API keys file '{file_path}' not found.\n"
            f"Please create it by copying 'api_keys.txt.example' and adding your actual API keys."
        )

    keys = {}

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()

                # Skip empty lines and comments
                if not line or line.startswith('#'):
                    continue

                # Parse KEY=value format
                if '=' not in line:
                    raise ValueError(
                        f"Invalid format on line {line_num}: '{line}'\n"
                        f"Expected format: KEY=value"
                    )

                key, value = line.split('=', 1)
                key = key.strip()
                value = value.strip()

                if not key or not value:
                    raise ValueError(
                        f"Empty key or value on line {line_num}: '{line}'"
                    )

                keys[key] = value

    except Exception as e:
        if isinstance(e, (FileNotFoundError, ValueError)):
            raise
        raise ValueError(f"Error reading API keys file: {str(e)}")

    return keys


def load_config(config_path: str = "config/config.yaml") -> Dict[str, Any]:
    """
    Load configuration from YAML file.

    Args:
        config_path: Path to the configuration file

    Returns:
        Dictionary containing configuration settings

    Raises:
        FileNotFoundError: If the config file doesn't exist
        yaml.YAMLError: If the YAML is invalid
    """
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file '{config_path}' not found.")

    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        return config
    except yaml.YAMLError as e:
        raise ValueError(f"Error parsing configuration file: {str(e)}")


def get_provider_client(provider: APIProvider, api_key: str, config: Dict[str, Any]) -> Any:
    """
    Initialize and return an LLM provider client.

    Args:
        provider: The LLM provider to use
        api_key: API key for the provider
        config: Configuration dictionary containing model settings

    Returns:
        Initialized client object (OpenAI or Anthropic)

    Raises:
        ValueError: If the provider is not supported or API key is invalid
        ImportError: If the required library is not installed
    """
    if provider == APIProvider.OPENAI:
        try:
            from openai import OpenAI
        except ImportError:
            raise ImportError(
                "OpenAI library not installed. "
                "Install it with: pip install openai"
            )

        if not api_key or api_key == "your_openai_api_key_here":
            raise ValueError(
                "Invalid OpenAI API key. "
                "Please add your actual API key to api_keys.txt"
            )

        client = OpenAI(api_key=api_key)
        return client

    elif provider == APIProvider.ANTHROPIC:
        try:
            from anthropic import Anthropic
        except ImportError:
            raise ImportError(
                "Anthropic library not installed. "
                "Install it with: pip install anthropic"
            )

        if not api_key or api_key == "your_anthropic_api_key_here":
            raise ValueError(
                "Invalid Anthropic API key. "
                "Please add your actual API key to api_keys.txt"
            )

        client = Anthropic(api_key=api_key)
        return client

    else:
        raise ValueError(f"Unsupported provider: {provider}")


def validate_provider_key(provider: APIProvider, api_keys: Dict[str, str]) -> str:
    """
    Validate that the API key exists for the selected provider.

    Args:
        provider: The selected LLM provider
        api_keys: Dictionary of loaded API keys

    Returns:
        The API key for the provider

    Raises:
        ValueError: If the API key is missing
    """
    key_name = f"{provider.value.upper()}_API_KEY"

    if key_name not in api_keys:
        raise ValueError(
            f"API key for {provider.value} not found in api_keys.txt.\n"
            f"Please add '{key_name}=your_key_here' to the file."
        )

    api_key = api_keys[key_name]

    if not api_key or api_key.startswith("your_"):
        raise ValueError(
            f"Invalid API key for {provider.value}.\n"
            f"Please replace the placeholder with your actual API key."
        )

    return api_key
