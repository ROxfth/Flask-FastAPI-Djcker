import logging


root_logger = logging.getLogger()
module_logger = logging.getLogger('module_logger')
submodule_logger = logging.getLogger('module_logger.submodule_logger')
submodule_logger.setLevel(logging.DEBUG)


def main():
    print(root_logger)
    print(module_logger)
    print(submodule_logger)
    print(submodule_logger.parent)
    submodule_logger.debug('debug message')


if __name__ == '__main__':
    main()
