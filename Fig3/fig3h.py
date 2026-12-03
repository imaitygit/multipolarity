import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(3,3))
# Mode 5
import numpy as np
import matplotlib.pyplot as plt

shift = 1.4 - 0.854411
E_ex = np.array([0.854855, 0.854713, 0.854623, 0.854525, 
        0.854411, 
        0.854319, 0.854200, 0.854126, 0.854004])
Disp = np.array([-0.08, -0.06, -0.04, -0.02, 0.0, 0.02,
0.04, 0.06, 0.08])
plt.plot(Disp, E_ex+shift, marker='o', linestyle='-.', color='blue')

# Mode 10
shift = 1.4 - 0.854412
E_ex_2 = np.array([0.852122, 0.852697, 0.853278, 0.853848, 
        0.854412, 
        0.854980, 0.855585, 0.856177, 0.856748])
Disp_2 = np.array([-0.08, -0.06, -0.04, -0.02, 
                 0.0, 
                 0.02, 0.04, 0.06, 0.08])
plt.plot(Disp_2, E_ex_2+shift, marker='s', linestyle='-.', 
         color='orange')

# Mode 11
shift = 1.4 - 0.854410
E_ex_3 = np.array([0.849968, 0.851028, 0.852141, 0.853242, 
        0.854410, 
        0.855584, 0.856757, 0.857938, 0.859148])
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
