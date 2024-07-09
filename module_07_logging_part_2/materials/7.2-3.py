import logging.config
from declarative_approach.logging_config import dict_config

logging.config.dictConfig(dict_config)

# sub_1 = logging.getLogger('sub_1')
# sub_1.setLevel(logging.INFO)
#
# sub_2 = logging.getLogger('sub_2')
#
# sub_sub_1 = logging.getLogger('sub_sub_1')
# sub_sub_1.setLevel(logging.DEBUG)
#
# custom_handler = logging.StreamHandler()
# root_logger.addHandler(custom_handler)
# sub_1.addHandler(custom_handler)
# sub_2.addHandler(custom_handler)
# sub_sub_1.addHandler(custom_handler)
# formatter = logging.Formatter(fmt="%(name)s || %(levelname)s || %(message)s || %(module)s.%(funcName)s:%(levelno)s")
# custom_handler.setFormatter(formatter)

sub_1 = logging.getLogger('module_logger.sub_1')
sub_1.setLevel(logging.DEBUG)

sub_2 = logging.getLogger('module_logger.sub_2')
sub_2.setLevel(logging.DEBUG)


def main():
    sub_1.debug("Hi there sub_1")
    sub_2.debug("Hi there sub_2")


if __name__ == '__main__':
    main()
