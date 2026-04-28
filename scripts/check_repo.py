import os
p = 'repo'
print('repo exists:', os.path.exists(p))
if os.path.exists(p):
    for root, dirs, files in os.walk(p):
        print('ROOT:', root)
        print('DIRS:', dirs[:10])
        print('FILES:', files[:20])
        break
else:
    print('repo not cloned')
