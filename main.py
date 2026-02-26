from shell import EDAShell
from config import Config
from logger import setup_logger

def main():
    config = Config("config/eda_config.yaml")
    setup_logger(config.get("log_level", "INFO"))
    shell = EDAShell(config)
    shell.run()

if __name__ == "__main__":
    main()
