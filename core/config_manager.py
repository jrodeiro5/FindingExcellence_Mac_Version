"""
Configuration management module (Mac Version).

This module handles loading and saving application configuration,
with Mac-specific path handling and application support directory.
"""

import json
import os
import logging
import platform

# Default configuration file
CONFIG_FILE = "finding_excellence_config.json"

class ConfigManager:
    """
    Manages application configuration with Mac-specific optimizations.
    """
    
    def __init__(self, config_file=CONFIG_FILE):
        """
        Initialize the configuration manager.
        
        Args:
            config_file: Path to the configuration file
        """
        self.platform = platform.system()
        self.config_file = self._get_config_path(config_file)
        self.config = self._load_config()
    
    def _get_config_path(self, config_file):
        """
        Get the appropriate configuration file path for the platform.
        
        Args:
            config_file: Base config file name
            
        Returns:
            str: Full path to configuration file
        """
        if self.platform == "Darwin":
            # Mac-specific: Use Application Support directory
            app_support = os.path.expanduser("~/Library/Application Support")
            app_dir = os.path.join(app_support, "FindingExcellence")
            
            # Create directory if it doesn't exist
            try:
                os.makedirs(app_dir, exist_ok=True)
            except OSError as e:
                logging.warning(f"Could not create app support directory: {e}")
                # Fall back to current directory
                return config_file
            
            return os.path.join(app_dir, config_file)
        else:
            # Other platforms: use current directory
            return config_file
    
    def _load_config(self):
        """
        Load configuration from file.
        
        Returns:
            dict: Configuration data
        """
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    logging.info(f"Configuration loaded from: {self.config_file}")
                    return config
        except Exception as e:
            logging.error(f"Error loading configuration: {e}")
        
        # Return default configuration with Mac-specific paths
        default_config = self._get_default_config()
        logging.info("Using default configuration")
        return default_config
    
    def _get_default_config(self):
        """
        Get default configuration values.
        
        Returns:
            dict: Default configuration
        """
        default_config = {
            "window_geometry": "1000x750",
            "last_search_keywords": [],
            "recent_searches": [],
            "export_format": "csv",
            "case_sensitive": False,
            "max_workers": 4,
            "log_level": "INFO"
        }
        
        # Add Mac-specific default paths
        if self.platform == "Darwin":
            home_dir = os.path.expanduser("~")
            default_config["default_search_paths"] = [
                os.path.join(home_dir, "Documents"),
                os.path.join(home_dir, "Downloads"),
                os.path.join(home_dir, "Desktop")
            ]
        
        return default_config
    
    def save_config(self):
        """
        Save current configuration to file.
        """
        try:
            # Ensure directory exists
            config_dir = os.path.dirname(self.config_file)
            if config_dir and not os.path.exists(config_dir):
                os.makedirs(config_dir, exist_ok=True)
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
            logging.info(f"Configuration saved to: {self.config_file}")
        except Exception as e:
            logging.error(f"Error saving configuration: {e}")
            return False
        return True
    
    def get(self, key, default=None):
        """
        Get a configuration value.
        
        Args:
            key: Configuration key
            default: Default value if key doesn't exist
            
        Returns:
            Value for the given key or default
        """
        return self.config.get(key, default)
    
    def set(self, key, value):
        """
        Set a configuration value.
        
        Args:
            key: Configuration key
            value: Configuration value
            
        Returns:
            bool: True if successful
        """
        self.config[key] = value
        return True
    
    def update(self, new_values):
        """
        Update multiple configuration values.
        
        Args:
            new_values: Dictionary of new values
            
        Returns:
            bool: True if successful
        """
        self.config.update(new_values)
        return True
    
    def get_search_paths(self):
        """
        Get the configured search paths.
        
        Returns:
            list: List of search paths
        """
        paths = self.get("default_search_paths", [])
        if not paths and self.platform == "Darwin":
            # Return Mac defaults if none configured
            home_dir = os.path.expanduser("~")
            paths = [
                os.path.join(home_dir, "Documents"),
                os.path.join(home_dir, "Downloads"),
                os.path.join(home_dir, "Desktop")
            ]
        return paths
    
    def add_recent_search(self, search_term):
        """
        Add a search term to recent searches.
        
        Args:
            search_term: Search term to add
        """
        recent = self.get("recent_searches", [])
        if search_term in recent:
            recent.remove(search_term)
        recent.insert(0, search_term)
        
        # Keep only the last 10 searches
        recent = recent[:10]
        self.set("recent_searches", recent)
