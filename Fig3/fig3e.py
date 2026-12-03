import numpy as np
import matplotlib.pyplot as plt

plt.figure(figsize=(3,3))
# Mode 5
import numpy as np
import matplotlib.pyplot as plt

shift = 1.4 - 0.879582
E_ex = np.array([0.880593, 0.880318, 0.880095, 0.879856, 
        0.879582, 
        0.879340, 0.879103, 0.878841, 0.878566])
Disp = np.array([-0.08, -0.06, -0.04, -0.02, 0.0, 0.02,
0.04, 0.06, 0.08])
plt.plot(Disp, E_ex+shift, marker='o', linestyle='-.', color='blue')

# Mode 10
shift = 1.4 - 0.879585
E_ex_2 = np.array([0.882600, 0.881846, 0.881090, 0.880349, 
        0.879585, 
        0.878827, 0.878112, 0.877356, 0.876618])
Disp_2 = np.array([-0.08, -0.06, -0.04, -0.02, 
                 0.0, 
                 0.02, 0.04, 0.06, 0.08])
plt.plot(Disp_2, E_ex_2+shift, marker='s', linestyle='-.', 
         color='orange')

# Mode 11
shift = 1.4 - 0.879585
E_ex_3 = np.array([0.882781, 0.881941, 0.881166, 0.880369, 
        0.879585, 
        0.878833, 0.878059, 0.877338, 0.876599])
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

plt.savefig("Exciton_Phonon_-0.0063.png", dpi=300, bbox_inches='tight',
           transparent=True, pad_inches=0.1)
plt.show()
