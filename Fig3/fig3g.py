import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(3,3))
# Mode 5
import numpy as np
import matplotlib.pyplot as plt

shift = 1.4 - 0.826706
E_ex = np.array([0.827749, 0.827445, 0.827193, 0.826949, 
        0.826706, 
        0.826474, 0.826237, 0.826023, 0.825771])
Disp = np.array([-0.08, -0.06, -0.04, -0.02, 0.0, 0.02,
0.04, 0.06, 0.08])
plt.plot(Disp, E_ex+shift, marker='o', linestyle='-.', color='blue')

# Mode 10
shift = 1.4 - 0.826706
E_ex_2 = np.array([0.824825, 0.825324, 0.825783, 0.826237, 
        0.826706, 
        0.827219, 0.827711, 0.828246, 0.828710])
Disp_2 = np.array([-0.08, -0.06, -0.04, -0.02, 
                 0.0, 
                 0.02, 0.04, 0.06, 0.08])
plt.plot(Disp_2, E_ex_2+shift, marker='s', linestyle='-.', 
         color='orange')

# Mode 11
shift = 1.4 - 0.826704
E_ex_3 = np.array([0.818662, 0.820609, 0.822658, 0.824713, 
        0.826704, 
        0.828716, 0.830767, 0.832841, 0.834863])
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

plt.savefig("Exciton_Phonon_0.0063.png", dpi=300, bbox_inches='tight',
           transparent=True, pad_inches=0.1)
plt.show()
