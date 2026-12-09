import getpass

from django.contrib.auth.management import get_default_username
from django.contrib.auth.management.commands.createsuperuser import (
    Command as DjangoCreateSuperuserCommand,
)
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError


class Command(DjangoCreateSuperuserCommand):
    def handle(self, *args, **options):
        if not options["interactive"]:
            return super().handle(*args, **options)

        if hasattr(self.stdin, "isatty") and not self.stdin.isatty():
            return super().handle(*args, **options)

        database = options["database"]
        username_field = self.UserModel._meta.get_field(
            self.UserModel.USERNAME_FIELD
        )
        username = options[self.UserModel.USERNAME_FIELD]
        if username is None:
            default_username = get_default_username(database=database)
            while username is None:
                message = self._get_input_message(username_field, default_username)
                username = self.get_input_data(
                    username_field, message, default_username
                )
                if username:
                    error = self._validate_username(
                        username, username_field.verbose_name, database
                    )
                    if error:
                        self.stderr.write(error)
                        username = None

        user_data = {self.UserModel.USERNAME_FIELD: username}
        fake_user_data = {self.UserModel.USERNAME_FIELD: username}

        for field_name in self.UserModel.REQUIRED_FIELDS:
            field = self.UserModel._meta.get_field(field_name)
            value = options[field_name]
            if value is not None:
                value = field.clean(value, None)
            while value is None:
                value = self.get_input_data(field, self._get_input_message(field))
            user_data[field_name] = value
            fake_user_data[field_name] = value

        while True:
            password = getpass.getpass("Password: ")
            confirmation = getpass.getpass("Password (again): ")
            if password != confirmation:
                self.stderr.write("Error: Your passwords didn't match.")
                continue
            if not password.strip():
                self.stderr.write("Error: Blank passwords aren't allowed.")
                continue
            try:
                validate_password(password, self.UserModel(**fake_user_data))
            except ValidationError as error:
                self.stderr.write("\n".join(error.messages))
                continue
            break

        user_data["password"] = password
        self.UserModel._default_manager.db_manager(database).create_superuser(
            **user_data
        )
        if options["verbosity"] >= 1:
            self.stdout.write("Superuser created successfully.")
