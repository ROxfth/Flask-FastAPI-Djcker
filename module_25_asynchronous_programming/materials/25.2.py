import inspect
from typing import Iterator, Generator


# def simple_gen() -> Iterator[str]:
#     yield 'something'
#
#
# print(type(simple_gen))
# print(type(simple_gen()))
#
# g = simple_gen()
# print(g)
# print(g.__iter__())
# print(g.__next__())
# print(g.__next__())


# def heavy_computation() -> Iterator[int]:
#     for i in range(10000000000000000000000000000000000000000):
#         yield i ** 2
#
#
# g = heavy_computation()
# for i in range(10):
#     print(next(g))


# def get_states() -> Iterator[int]:
#     for i in range(3):
#         yield i
#
#
# g = get_states()
# print(inspect.getgeneratorstate(g))
# print(next(g))
# print(inspect.getgeneratorstate(g))
# print(next(g))
# print(next(g))
# try:
#     next(g)
# except StopIteration:
#     pass
# print(inspect.getgeneratorstate(g))



# def get_states() -> Iterator[int]:
#     for i in range(3):
#         yield i
#
#
# g = get_states()
# next(g)
# g.close()
# print(inspect.getgeneratorstate(g))
# next(g)



# def get_close_method() -> Iterator[int]:
#     for i in range(3):
#         try:
#             yield i
#         except StopIteration:
#             print(f'Exit with {i}')
#             return
#
#
# g = get_close_method()
# next(g)
# g.close()



# def get_send_method() -> Generator[None, int, None]:
#     something = yield
#     print(something)
#
#
# g = get_send_method()
# next(g)
# g.send(42)



# def get_with_send() -> Generator[None, int, str]:
#     item = 0
#     while True:
#         outer_item = yield item
#         print(f'{item=}')
#         print(f'{outer_item=}')
#         item += 1
#
#
# g = get_with_send()
# # next(g)
# g.send(None)
# g.send(42)
# g.send(41)



def sub_gen():
    val = yield
    print(f'{val=}')


def main_gen():
    gen = sub_gen()
    yield from gen


gen = main_gen()
gen.send(None)
gen.send('None')
