import time
import subprocess
from pprint import pprint

# def simple_popen():
#     p = subprocess.Popen([
#         'python',
#         'test_program.py'
#     ])
#     return p.communicate()


# def run_program():
#     start = time.time()
#     procs = []
#     for pnum in range(1, 6):
#         p = subprocess.Popen(
#             ['python', 'test_program.py'],
#             stdout=subprocess.PIPE,
#             stderr=subprocess.PIPE
#         )
#         print('Process number {} started. PID: {}'.format(
#             pnum, p.pid
#         ))
#         procs.append(p)
#
#     for proc in procs:
#         proc.wait()
#         if b'Done' in proc.stdout.read() and proc.returncode == 0:
#             print('Process with PID {} ended successfully'.format(proc.pid))
#
#     print('Done in {}'.format(time.time() - start))
#
#
# # if __name__ == '__main__':
# #     res = simple_popen()
#
# if __name__ == '__main__':
#     run_program()

sub = subprocess.Popen(['lsof', '+wt', '-i' ':443'], stdout=subprocess.PIPE)
full_list = [int(pid) for pid in sub.communicate()[0].decode().strip().split('\n')]
pprint(full_list)
# for n, a in enumerate(cleared_list):
#     if n % 9 == 1:
#         print('*'*11, a)
