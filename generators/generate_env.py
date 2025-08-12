import argparse
import configparser
import os
import re
import subprocess

parser = argparse.ArgumentParser()

parser.add_argument("--environment", "-e", type=str)


class CaseSensitiveConfigParser(configparser.ConfigParser):
    def optionxform(self, optionstr):
        return optionstr


def resolve_value(value, previous_vars):
    def replace_var(match):
        var_name = match.group(1)
        return previous_vars.get(var_name, os.environ.get(var_name, ""))

    find_env_variables_to_replace = r"\$\{([^}]+)\}"

    value = re.sub(find_env_variables_to_replace, replace_var, value)

    if value.startswith("$(") and value.endswith(")"):
        command = value[2:-1]
        try:
            return subprocess.check_output(command, shell=True).decode().strip()
        except subprocess.CalledProcessError:
            return ""
    return value


def process_env_value(input_file, output_file):
    config = CaseSensitiveConfigParser()
    config.read(input_file)

    resolved_config = CaseSensitiveConfigParser()

    previous_vars = dict(os.environ)

    final_text = ""

    for section in config.sections():
        resolved_config.add_section(section)
        for key, value in config.items(section):
            resolved_value = resolve_value(value, previous_vars)
            previous_vars[key] = resolved_value
            resolved_config.set(section, key, resolved_value)
            final_text += f"{key}={resolved_value}\n"
        final_text += "\n"

    with open(output_file, "w") as new_config_file:
        new_config_file.write(final_text)


def main(args):
    process_env_value(f"configurations/{args.environment}.cfg", ".env")


if __name__ == "__main__":
    arg_parser = parser.parse_args()
    main(arg_parser)
