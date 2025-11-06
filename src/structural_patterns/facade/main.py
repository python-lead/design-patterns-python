"""
Semi-realistic example of the Facade pattern, demonstrating a NestedAccessSettingsFacade.

This facade provides a unified interface for accessing settings with a prioritized lookup from a mock database,
then environment variables, and finally a default value.
"""


class MockDatabaseORM:
    def __init__(self):
        self._settings = {
            "DEBUG": True,
        }

    def get(self, key: str):
        print(f"MockDatabaseORM: Attempting to get '{key}'")
        return self._settings.get(key)


class MockOSEnviron:
    def __init__(self):
        self._environ = {
            "APP_NAME": "design-patterns-python",
            "DEBUG": "False",
        }

    def get(self, key: str):
        print(f"MockOSEnviron: Attempting to get '{key}'")
        return self._environ.get(key)


class NestedAccessSettingsFacade:
    def __init__(self):
        self._db_settings = MockDatabaseORM()
        self._env_settings = MockOSEnviron()

    def get(self, key: str, default=None):
        value = self._db_settings.get(key)
        if value is not None:
            print(f"\tFound '{key}' in database.")
            return value

        value = self._env_settings.get(key)
        if value is not None:
            print(f"\tFound '{key}' in environment.")
            # Basic type conversion for common cases, e.g., "False" to False
            if isinstance(value, str) and value.lower() == "true":
                return True
            if isinstance(value, str) and value.lower() == "false":
                return False
            return value

        print(f"\t'{key}' not found, returning default.")
        return default


if __name__ == "__main__":
    settings = NestedAccessSettingsFacade()

    print("\nTesting nested priority settings retrieval\n")

    print("Case 1: Found in DB")
    debug_setting = settings.get("DEBUG")
    print(f"DEBUG: {debug_setting} (Expected: True, from DB)\n")

    print("Case 2: Found in ENV (not in DB)")
    app_name_setting = settings.get("APP_NAME")
    print(
        f"APP_NAME: {app_name_setting} (Expected: design-patterns-python, from ENV)\n"
    )

    print("Case 3: Not found, using default")
    non_existent_setting = settings.get("NON_EXISTENT_SETTING", "default_value")
    print(
        f"NON_EXISTENT_SETTING: {non_existent_setting} (Expected: default_value, from default)\n"
    )

    print("Case 4: Not found, no default")
    non_existent_setting = settings.get("NON_EXISTENT_SETTING")
    print(
        f"NON_EXISTENT_SETTING: {non_existent_setting} (Expected: None, no default)\n"
    )

    """
    Execution outcome:
    
    Testing nested priority settings retrieval

    Case 1: Found in DB
    MockDatabaseORM: Attempting to get 'DEBUG'
        Found 'DEBUG' in database.
    DEBUG: True (Expected: True, from DB)
    
    Case 2: Found in ENV (not in DB)
    MockDatabaseORM: Attempting to get 'APP_NAME'
    MockOSEnviron: Attempting to get 'APP_NAME'
        Found 'APP_NAME' in environment.
    APP_NAME: design-patterns-python (Expected: design-patterns-python, from ENV)
    
    Case 3: Not found, using default
    MockDatabaseORM: Attempting to get 'NON_EXISTENT_SETTING'
    MockOSEnviron: Attempting to get 'NON_EXISTENT_SETTING'
        'NON_EXISTENT_SETTING' not found, returning default.
    NON_EXISTENT_SETTING: default_value (Expected: default_value, from default)
    
    Case 4: Not found, no default
    MockDatabaseORM: Attempting to get 'NON_EXISTENT_SETTING'
    MockOSEnviron: Attempting to get 'NON_EXISTENT_SETTING'
        'NON_EXISTENT_SETTING' not found, returning default.
    NON_EXISTENT_SETTING: None (Expected: None, no default)
    """
