import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(3,3))
# Mode 5
import numpy as np
import matplotlib.pyplot as plt

shift = 1.4 - 0.896429
E_ex = np.array([0.896413, 0.896445, 0.896458, 0.896463,
        0.896429,
        0.896431, 0.896433, 0.896421, 0.896362])
Disp = np.array([-0.08, -0.06, -0.04, -0.02, 0.0, 0.02,
0.04, 0.06, 0.08])
plt.plot(Disp, E_ex+shift, marker='o', linestyle='-.', color='blue')

# Mode 10
shift = 1.4 - 0.896430
E_ex_2 = np.array([0.897199, 0.897072, 0.896888, 0.896688, 
        0.896430, 
        0.896161, 0.895893, 0.895559, 0.895198])
Disp_2 = np.array([-0.08, -0.06, -0.04, -0.02, 
                 0.0, 
                 0.02, 0.04, 0.06, 0.08])
plt.plot(Disp_2, E_ex_2+shift, marker='s', linestyle='-.', 
         color='orange')

# Mode 11
shift = 1.4 - 0.896430
E_ex_3 = np.array([0.895364, 0.895656, 0.895957, 0.896240, 
        0.896430, 
        0.896614, 0.896720, 0.896799, 0.896806])
Disp_3 = np.array([-0.08, -0.06, -0.04, -0.02, 
                 0.0, 
                 0.02, 0.04, 0.06, 0.08])
plt.plot(Disp_3, E_ex_3+shift, marker='^', linestyle='-.', 
         color='gray')

plt.yticks([1.396, 1.398, 1.4, 1.402, 1.404],
           [r'-4', r'-2', r'0', r'2', r'4'],
           fontsize=12)
plt.xticks([-0.05, 0.0, 0.05],
           [r'$-0.05$', r'$0.0$', r'$0.05$'], 
           fontsize=12)
plt.ylim(1.395, 1.405)

plt.savefig("Exciton_Phonon_-0.0021.png", dpi=300, bbox_inches='tight',
           transparent=True, pad_inches=0.1)
plt.show()
