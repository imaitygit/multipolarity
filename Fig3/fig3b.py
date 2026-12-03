import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(3,3))
# Mode 5
E_ex = np.array([0.84340, 0.84323, 0.84306, 0.84290, 
                 0.84269, 
                 0.84251, 0.84232, 0.84218, 0.84200])
Disp = np.array([-0.08, -0.06, -0.04, -0.02, 
                  0.0, 
                  0.02, 0.04, 0.06, 0.08])
shift = 1.4 - 0.84269

plt.plot(Disp, E_ex+shift, marker='o', linestyle='-', 
         color='blue')

# Mode 8
shift = 1.4 - 0.84268
E_ex_2 = np.array([0.84757, 0.84636, 0.84513, 0.84393, 
                   0.84268, 
                   0.84150, 0.84031, 0.83915, 0.83795])
Disp_2 = np.array([-0.08, -0.06, -0.04, -0.02, 
                   0.0, 
                   0.02, 0.04, 0.06, 0.08])
plt.plot(Disp_2, E_ex_2+shift, marker='s', linestyle='-', 
         color='orange')

plt.yticks([1.396, 1.398, 1.4, 1.402, 1.404],
           [r'-4', r'-2', r'0', r'2', r'4'],
           fontsize=12)
plt.xticks([-0.05, 0.0, 0.05],
           [r'$-0.05$', r'$0.0$', r'$0.05$'], 
           fontsize=12)
plt.ylim(1.395, 1.405)

plt.savefig("Exciton_Phonon_-0.0063.png", dpi=300, bbox_inches='tight',
           transparent=True, pad_inches=0.1)

plt.show()
