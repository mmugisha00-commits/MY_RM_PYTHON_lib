# -*- coding: utf-8 -*-
"""
Some variables are written in the book as x_1,2 but hence cannot be denoted in that way in the code so are referred to as x_12
a variable which in the book is written as x__* is written in the code as x__star


This folder will contain - for student's reference - expressions from Roloff & Matek. 
These expressions are only for internal use and e.g. for studying/answering the exam. 
These expressions may never and under no exception be distributed or shared to anyone else 
and serve only for the purpose of students that follow the KULeuven courses on dimensioning of machine parts 
By using these files you commit to adhering to this condition ! 
"""

import sympy as sp
from IPython.display import display



class InvoluteGear:

    ( _d , _F , _sigma_H, _y_alpha, _p , _F_t , _f_HBeta , _m , _alpha , _alpha_sp, _alpha_n, _z , _d_b , _p_b , _h_a , _h_ap , _d_a , _h_v , _h_vp , _c , _d_v , _d_12 , _z_12 , _d_1 ,
      _d_2 , _z_1 , _z_2 , _omega_1 , _omega_2 , _n_1 , _n_2 , _z_bigWheel , _z_smallWheel , _d_a1 , _a_d , _u , _d_a2 ,
      _d_b1 , _d_b2 , _g_a , _p_i , _epsilon_alpha , _x , _V , _z__1_g , _z_g , _d_r1 , _d_r2 , _alpha_r , _a , _k ,
      _k__star , _x_1 , _x_2 , _V_1 , _V_2 , _d_y , _a_a , _a_sp , _e_y , _e , _Nu , _SigmaA_sti , _Deltaj_ae , _SigmaA_sni , _beta ,
      _SigmaA_ste , _Deltaj_ai , _SigmaA_sne , _j_tMax , _j_tMin , _A_a , _a_n , _z_n , _W_k , _j_a , _d_sp , _s_a , _s_y ,
      _epsilon_a , _x_limit , _i , _d_v12 , _i_1 , _i_2 , _i_n , _u_1 , _u_2 , _u_n , _m__1_n , _d_shaft , _m__2_n ,
      _m__3_n , _psi_d , _sigma_FVLim1 , _T_1eq , _T_1 , _sigma_HLim , _T_1Nom , _F_t1 , _T_2Nom , _F_t2 , _F_t12 ,
      _F_bn12 , _T_12 , _d_r12 , _F_r12 , _F_a12 , _K_v , _K_1 , _K_A , _b , _K_2 , _K_3 , _K_HBeta , _K_VBeta ,
      _F_betaY , _F_m , _N_f , _f_as , _K__1 , _l , _s , _d_as , _f_ma , _q_H , _F_betaX , _F_betaXMin , _y_beta ,
      _N_v , _h , _K_HAlpha , _K_VAlpha , _c_gama , _f_pe , _y_a , _F_tH , _epsilon_gama , _K_VTot , _K_V , _K_VX ,
      _M , _W , _sigma_b , _alpha_Fin , _H_Fin , _s_Vn , _alpha_w , _Y_Va , _sigma_V0 , _m_n , _Y_Ka , _Y_epsilon ,
      _Y_beta , _sigma_V012 , _sigma_VG , _sigma_VLim , _Y_ST , _Y_NT , _Y_deltaRelT , _Y_RRelT , _Y_X , _S_V12 ,
      _sigma_VG12 , _sigma_V12 , _S_VMin , _sigma_HMax , _sigma_max , _rho , _E , _nu , _alpha_y2 , _alpha_y1 , _rho_y ,
      _sigma_HY , _sigma_HC , _Z_H , _Z_E , _sigma_H0 , _Z_epsilon , _Z_beta , _K_HTot , _Z_NT , _Z_L , _Z_vir , _Z_R ,
      _Z_M , _Z_X , _sigma_HG12 , _S_HMin , _S_H12 ) =  \
    sp.symbols('d , F, sigma_H , y_alpha, p , F_t , f_HBeta , m ,alpha ,alpha_sp ,alpha_n ,z ,d_b ,p_b ,h_a ,h_ap ,d_a ,h_v ,h_vp ,c ,d_v ,d_12 ,z_12 ,d_1 ,d_2 ,z_1 ,z_2 ,omega_1'
               ' ,omega_2 ,n_1 ,n_2 ,z_bigWheel ,z_smallWheel ,d_a1 ,a_d ,u ,d_a2 ,d_b1 ,d_b2 ,g_a ,p_i ,epsilon_alpha ,x'
               ' ,V ,z__1_g ,z_g ,d_r1 ,d_r2 ,alpha_r ,a ,k ,k__star ,x_1 ,x_2 ,V_1 ,V_2 ,d_y ,a_a ,a_sp ,e_y ,e ,Nu ,SigmaA_sti'
               ' ,Deltaj_ae ,SigmaA_sni ,beta ,SigmaA_ste ,Deltaj_ai ,SigmaA_sne ,j_tMax ,j_tMin ,A_a ,a_n ,z_n ,W_k ,j_a ,d_sp ,s_a ,s_y ,'
               'epsilon_a ,x_limit ,i ,d_v12 ,i_1 ,i_2 ,i_n ,u_1 ,u_2 ,u_n ,m__1_n ,d_shaft ,m__2_n ,m__3_n ,psi_d ,'
               'sigma_FVLim1 ,T_1eq ,T_1 ,sigma_HLim ,T_1Nom ,F_t1 ,T_2Nom ,F_t2 ,F_t12 ,F_bn12 ,T_12 ,d_r12 ,F_r12 ,'
               'F_a12 ,K_v ,K_1 ,K_A ,b ,K_2 ,K_3 ,K_HBeta ,K_VBeta ,F_betaY ,F_m ,N_f ,f_as ,K__1 ,l ,s ,d_as ,f_ma ,'
               'q_H ,F_betaX ,F_betaXMin ,y_beta ,N_v ,h ,K_HAlpha ,K_VAlpha ,c_gama ,f_pe ,y_a ,F_tH ,epsilon_gama ,'
               'K_VTot ,K_V ,K_VX ,M ,W ,sigma_b ,alpha_Fin ,H_Fin ,s_Vn ,alpha_w ,Y_Va ,sigma_V0 ,m_n ,Y_Ka ,Y_epsilon '
               ',Y_beta ,sigma_V012 ,sigma_VG ,sigma_VLim ,Y_ST ,Y_NT ,Y_deltaRelT ,Y_RRelT ,Y_X ,S_V12 ,sigma_VG12 ,'
               'sigma_V12 ,S_VMin ,sigma_HMax ,sigma_max ,rho ,E ,nu ,alpha_y2 ,alpha_y1 ,rho_y ,sigma_HY ,sigma_HC ,Z_H'
               ' ,Z_E ,sigma_H0 ,Z_epsilon ,Z_beta ,K_HTot ,Z_NT ,Z_L ,Z_vir ,Z_R ,Z_M ,Z_X ,sigma_HG12 ,S_HMin ,S_H12 ')

    listOfSymbols = {
        _d:               'd              # [mm] pitch circle diameter' \
        , _F:             'F              # [N] ' \
        , _epsilon_gama:  'epsilon_gama   # [] paasage ratio '
        , _sigma_H:       'sigma_H        # []'
        , _y_alpha:       'y_alpha        # []'
        , _p:             'p              # [rad] pitch' \
        , _m:             'm              # [mm] modulus which is pitch dependent' \
        , _F_t:           'F_t            # [N] nominal circumferential force ' \
        , _f_HBeta:       'f_HBeta        # [] ' \
        , _alpha:         'alpha          # [rad] pressure angle (profile angle) according to DIN 867 ' \
        , _alpha_sp:      'alpha_sp       # [rad] ' \
        , _alpha_n:       'alpha_n        # [rad] ' \
        , _z:             'z              # [] number of teeth' \
        , _d_b:           'd_b            # [mm] circle base diameter' \
        , _p_b:           'p_b            # [mm] perimeter base pitch' \
        , _h_a:           'h_a            # [] roll of circle' \
        , _h_ap:          'h_ap           # []' \
        , _d_a:           'd_a            # [] ' \
        , _h_v:           'h_v            # []' \
        , _h_vp:          'h_vp           # []' \
        , _c:             'c              # [mm] top clearance for gear according to DIN867' \
        , _d_v:           'd_v            # []' \
        , _d_12:          'd_12           # [mm] pitch circle diameters 𝑑1 and 𝑑2 (index 1 for driver 1,'
                                            ' index 2 for follower 2) ' \
        , _z_12:          'z_12           # []' \
        , _d_1:           'd_1            # [mm] pitch circle diameter of small wheel' \
        , _d_2:           'd_2            # [mm] pitch circle diameter of big wheel' \
        , _z_1:           'z_1            # [] # of tooth of small wheel' \
        , _z_2:           'z_2            # [] # of tooth of big wheel' \
        , _omega_1:       'omega_1        # [rad/s] angular velocity' \
        , _omega_2:       'omega_2        # [rad/s] angular velocity' \
        , _n_1:           'n_1            # []' \
        , _n_2:           'n_2            # []' \
        , _z_bigWheel:    'z_bigWheel     # [] # of tooth of big wheel' \
        , _z_smallWheel:  'z_smallWheel   # [] # of tooth of small wheel' \
        , _d_a1:          'd_a1           # [mm] top circle diameter according to equation (21.6)' \
        , _a_d:           'a_d            # [mm] zero-profile shift distance according to equation (21.8)' \
        , _u:             'u              # [] tooth ratio z_2/z_1 ' \
        , _d_a2:          'd_a2           # [mm] top circle diameter according to equation (21.6)' \
        , _d_b1:          'd_b1           # [mm] base circle diameter according to equation (21.2)' \
        , _d_b2:          'd_b2           # [mm] base circle diameter according to equation (21.2)' \
        , _g_a:           'g_a            # [] engagement path 21.12' \
        , _p_i:           'p_i            # [] engagement pitch' \
        , _epsilon_alpha: 'epsilon_alpha  # [] engagement quotient 21.13' \
        , _x:             'x              # [] The profile shift factor 𝑥 (as part of the modulus)' \
        , _V:             'V              # [mm] distance shifted from pitch of circle 21.15' \
        , _z__1_g:        'z__1_g         # [] practical limit number of teeth ' \
        , _z_g:           'z_g            # []  limit number or minimum number of teeth' \
        , _d_r1:          'd_r1           # [mm]  operating rolling circles diameter' \
        , _d_r2:          'd_r2           # [mm] operating rolling circles diameter' \
        , _alpha_r:       'alpha_r        # [rad] roller pressure angle' \
        , _a:             'a              # [mm] specific center distance' \
        , _k:             'k              # [] addendum factor' \
        , _k__star:       'k__star        # []  𝑦 − 𝛴𝑥 Addendum change factor, when y is the pitch circle distance '
                                            'factor from (21.20)' \
        , _x_1:           'x_1            # [] Profile shift factor of pinion 1' \
        , _x_2:           'x_2            # [] Profile shift factor of  wheel 2' \
        , _V_1:           'V_1            # [mm] distance shifted from pitch of circle 21.15' \
        , _V_2:           'V_2            # [mm] distance shifted from pitch of circle 21.15' \
        , _d_y:           'd_y            # [rad] halve tooth thickness angle 𝜓 (see also figure 21-1)' \
        , _a_a:           'a_a            # []' \
        , _a_sp:          'a_sp           # []' \
        , _e_y:           'e_y            # [mm] hole width' \
        , _e:             'e              # []' \
        , _Nu:            'Nu             # [] Half tooth space angle' \
        , _SigmaA_sti:    'SigmaA_sti     # [] minimum theoretical radial play follows from the tooth thickness deviations ( transverse cross-section)' \
        , _Deltaj_ae:     'Deltaj_ae      # []' \
        , _SigmaA_sni:      'SigmaA_sni   # [] minimum theoretical radial play follows from the tooth thickness deviations ( normal cross-section)' \
        , _beta:          'beta           # [rad]' \
        , _SigmaA_ste:    'SigmaA_ste     # [] maximum theoretical radial play follows from the tooth thickness deviations ( transverse cross-section)' \
        , _Deltaj_ai:     'Deltaj_ai      # []' \
        , _SigmaA_sne:    'SigmaA_sne   # [] maximum theoretical radial play follows from the tooth thickness deviations ( normal cross-section)' \
        , _j_tMax:        'j_tMax         # [] Maximal theoretical radial play' \
        , _j_tMin:        'j_tMin         # [] Minimum theoretical radial play' \
        , _A_a:           'A_a            # []' \
        , _a_n:           'a_n            # []' \
        , _z_n:           'z_n            # []virtual number of teeth (number of teeth of the replacement cylindrical '
                                            'wheel, with straight teeth = 𝑧)' \
        , _W_k:           'W_k            # [] Nominal size for tooth width' \
        , _j_a:           'j_a            # []' \
        , _d_sp:          'd_sp           # [] teeth diameter when becoming pointed' \
        , _s_a:           's_a            # [] tooth thickness at top of circle ' \
        , _s_y:           's_y            # [] halve tooth thickness angle 𝜓 (see also figure 21-1)' \
        , _epsilon_a:     'epsilon_a      # [] engagment quotient' \
        , _x_limit:       'x_limit        # [] boundary value for x' \
        , _i:             'i              # [] gear ratio' \
        , _d_v12:         'd_v12          # [] pitch circl diameters for driver(1) and follower(2)' \
        , _i_1:           'i_1            # [] gear ratio of wheel 1' \
        , _i_2:           'i_2            # [] gear ratio of wheel 2' \
        , _i_n:           'i_n            # [] gear ration of wheel n' \
        , _u_1:           'u_1            # [] Ratio number of teeth of wheel 1' \
        , _u_2:           'u_2            # [] Ratio number of teeth of wheel 1' \
        , _u_n:           'u_n            # [] ratio number of teeth of wheel n' \
        , _m__1_n:        'm__1_n         # [] modulus for pinion on shaft or pinion-shaft' \
        , _d_shaft:       'd_shaft        # [mm] diameter of shaft' \
        , _m__2_n:        'm__2_n         # [] modulus for shaft distance a' \
        , _m__3_n:        'm__3_n         # [] modulus for shaft distance a' \
        , _psi_d:         'psi_d          # [] width-diameter ratio according to table 21-14a' \
        , _sigma_FVLim1:  'sigma_FVLim1   # [] resistance to tooth fracture of the pinion tooth base according to '
                                             'tables 20-1 and 20-2' \
        , _T_1eq:         'T_1eq          # [Nm] torque to be transmitted through the gear pair' \
        , _T_1:           'T_1            # [NM]' \
        , _sigma_HLim:    'sigma_HLim     # [] resistance to flank damage of the softest material according to '
                                            'ables 20-1 and 20-2' \
        , _T_1Nom:        'T_1Nom         # [Nm] nominal torque' \
        , _F_t1:          'F_t1           # [N] nominal circumferential force' \
        , _T_2Nom:        'T_2Nom         # [Nm] Nominal torque' \
        , _F_t2:          'F_t2           # [N] nominal circumferential force' \
        , _F_t12:         'F_t12          # [N] nominal circumferential force' \
        , _F_bn12:        'F_bn12         # [N] Tooth normal forces' \
        , _T_12:          'T_12           # [Nm] torque for circles 1 and 2' \
        , _d_r12:         'd_r12          # [mm] diameters for roller circles 1 and 2' \
        , _F_r12:         'F_r12          # [N] radial forces' \
        , _F_a12:         'F_a12          # [N] axial forces' \
        , _K_v:           'K_v            # [] Dynamic factor' \
        , _K_1:           'K_1            # [] factors according to table 21-15' \
        , _K_A:           'K_A            # [] Operating factor table 3-5' \
        , _b:             'b              # [mm] tooth width, with unequal wheel width the smallest tooth width' \
        , _K_2:           'K_2            # [] factors according to table 21-15' \
        , _K_3:           'K_3            # [] = 0,01 ⋅ 𝑧1⋅ 𝑣𝑡⋅ √𝑢2 ∕ (1 +𝑢2) ≤ 10 m/s' \
        , _K_HBeta:       'K_HBeta        # [] Load concentration factors table 21-18' \
        , _K_VBeta:       'K_VBeta        # [] Load concentration factors table 21-18' \
        , _F_betaY:       'F_betaY        # []  effective flank line deviation tbable 21-17' \
        , _F_m:           'F_m            # [N] Average load' \
        , _N_f:           'N_f            # []' \
        , _f_as:          'f_as           # []  flank line deviation due to deformation table 21-16a or equation 21.75' \
        , _K__1:          'K__1           # [] factor that takes into account the pinion position relative to the '
                                              'bearings, depending on 𝑠 and 𝑙; values according to table 21-16b' \
        , _l:             'l              # []' \
        , _s:             's              # []' \
        , _d_as:          'd_as           # [mm] pinion shaft diameter' \
        , _f_ma:          'f_ma           # [micro meter] manufacturing-dependent flank deviation' \
        , _q_H:           'q_H            # [1]' \
        , _F_betaX:       'F_betaX        # [] Deviation from the flank line' \
        , _F_betaXMin:    'F_betaXMin     # [] Minimum deviation from the flank line' \
        , _y_beta:        'y_beta         # [] run in value table 21-17' \
        , _N_v:           'N_v            # [] Factor for tooth base' \
        , _h:             'h              # [mm] tooth height' \
        , _K_HAlpha:      'K_HAlpha       # [] Perimeter factor tab;e 21-19' \
        , _K_VAlpha:      'K_VAlpha       # [] Perimeter factor tab;e 21-19' \
        , _c_gama:        'c_gama         # [] Engagement rigidity' \
        , _f_pe:          'f_pe           # [] Maximum value for engagement pitch deviation table 21-19b' \
        , _y_a:           'y_a            # [] inloopwaarde; value according to table 21-19c' \
        , _F_tH:          'F_tH           # [] relevant circumferential force, 𝐹𝑡𝐻 = 𝐹𝑡⋅ 𝐾𝐴 ⋅ 𝐾𝐻⋅ 𝐾' \
        , _K_VTot:        'K_VTot         # [] resulting load influence according to equation (21.81)' \
        , _K_V:           'K_V            # []' \
        , _K_VX:          'K_VX           # []' \
        , _M:             'M              # []' \
        , _W:             'W              # []' \
        , _sigma_b:       'sigma_b        # [] Nominal bending stress' \
        , _alpha_Fin:     'alpha_Fin      # []' \
        , _H_Fin:         'H_Fin          # []' \
        , _s_Vn:          's_Vn           # []' \
        , _alpha_w:       'alpha_w        # []' \
        , _Y_Va:          'Y_Va           # [] sahpe factor table 21-20a' \
        , _sigma_V0:      'sigma_V0       # [] local tooth root stress according to equation (21.82)' \
        , _m_n:           'm_n            # [] resulting load influence according to equation (21.81)' \
        , _Y_Ka:          'Y_Ka           # [] Notch factor table 21-20a' \
        , _Y_epsilon:     'Y_epsilon      # [] Engagment factor table 21-20b' \
        , _Y_beta:        'Y_beta         # [] Tooth angle factor table 21-20c' \
        , _sigma_V012:    'sigma_V012     # [] local tooth root stress according to equation (21.82' \
        , _sigma_VG:      'sigma_VG       # [] permissible tooth-base stress' \
        , _sigma_VLim:    'sigma_VLim     # [] nominal tooth base fatigue strength against bending of the test wheels'
                                             ' according to table 20-1 and table 20-2' \
        , _Y_ST:          'Y_ST           # [] From notch factor for test wheels ' \
        , _Y_NT:          'Y_NT           # [] Life span factor table 21-21a' \
        , _Y_deltaRelT:   'Y_deltaRe lT   # [] Relative support factor from table 21-21b' \
        , _Y_RRelT:       'Y_RRelT        # [] Relative roughness factor from table 21-21d' \
        , _Y_X:           'Y_X            # [] Size factor table 21-21d' \
        , _S_V12:         'S_V12          # [] safety of the tooth-base strength for pinion and wheel' \
        , _sigma_VG12:    'sigma_VG12     # []permissible tooth-base stress for pinion and wheel' \
        , _sigma_V12:     'sigma_V12      # [] nominal tooth base fatigue strength for pinion and wheel' \
        , _S_VMin:        'S_VMin         # [] minimum safety factor for the foot load.' \
        , _sigma_HMax:    'sigma_HMax     # [] max stress according to Hertz result' \
        , _sigma_max:     'sigma_max      # [] max stress' \
        , _rho:           'rho            # [] reduced radius of curveture' \
        , _E:             'E              # [] Young\'s Modulus' \
        , _nu:            'nu             # [] Poisson coefficient' \
        , _alpha_y2:      'alpha_y2       # [] Pressure angle from 𝑐𝑜𝑠 𝛼𝑦 = 𝑑 ⋅ 𝑐𝑜𝑠 𝛼 ∕ 𝑑�' \
        , _alpha_y1:      'alpha_y1       # [] Pressure angle from 𝑐𝑜𝑠 𝛼𝑦 = 𝑑 ⋅ 𝑐𝑜𝑠 𝛼 ∕ 𝑑�' \
        , _rho_y:         'rho_y          # [] radius of curveture' \
        , _sigma_HY:      'sigma_HY       # [] Egagement position Y' \
        , _sigma_HC:      'sigma_HC       # [] Stress in pole C' \
        , _Z_H:           'Z_H            # [] Geometry facotr 𝑍𝐻 = 2 ⋅ 𝑐𝑜𝑠 𝛽𝑏 ∕ 𝑐𝑜𝑠2 𝛼𝑡⋅ 𝑡𝑎𝑛 𝛼𝑟𝑡,' \
        , _Z_E:           'Z_E            # [] Elasticity factor  √0,175 ⋅ 𝐸.,  𝐸 = (2 ⋅ 𝐸1 ⋅ 𝐸2) ∕ (𝐸1 + 𝐸2) ' \
        , _sigma_H0:      'sigma_H0       # [] Contact stress' \
        , _Z_epsilon:     'Z_epsilon      # [] Engagement factor  values from table 21-22c' \
        , _Z_beta:        'Z_beta         # [] Tooth angle factor  𝑍𝛽 = √cos ' \
        , _K_HTot:        'K_HTot         # [] Load influence factor equation 21.81' \
        , _Z_NT:          'Z_NT           # [] Life span factor table 21-23d' \
        , _Z_L:           'Z_L            # [] Viscosity factor table 21-23a' \
        , _Z_vir:         'Z_vir          # [] Sliding factor table 21-23b' \
        , _Z_R:           'Z_R            # [] Roughness factor table 21-23c' \
        , _Z_M:           'Z_M            # [] Material Combination factor table 21-23e' \
        , _Z_X:           'Z_X            # [] Size factor table 21-21d' \
        , _sigma_HG12:    'sigma_HG12     # [] Allowable flank stress for circle 1 and 2' \
        , _S_HMin:        'S_HMin         # [] required minimum safety for contact strength' \
        , _S_H12:         'S_H12          # [] Safety flank strength' \
        }

    def __init__(self):

        # on initialization all values will be set to their symbolic counterpart
        self.d = self._d
        self.F = self._F
        self.y_alpha = self._y_alpha
        self.sigma_H = self._sigma_H
        self.p = self._p
        self.m = self._m
        self.F_t = self._F_t
        self.f_HBeta = self._f_HBeta
        self.alpha = self._alpha
        self.alpha_sp = self._alpha_sp
        self.alpha_n = self._alpha_n
        self.z = self._z
        self.d_b = self._d_b
        self.p_b = self._p_b
        self.h_a = self._h_a
        self.h_ap = self._h_ap
        self.d_a = self._d_a
        self.h_v = self._h_v
        self.h_vp = self._h_vp
        self.c = self._c
        self.d_v = self._d_v
        self.d_12 = self._d_12
        self.z_12 = self._z_12
        self.d_1 = self._d_1
        self.d_2 = self._d_2
        self.z_1 = self._z_1
        self.z_2 = self._z_2
        self.omega_1 = self._omega_1
        self.omega_2 = self._omega_2
        self.n_1 = self._n_1
        self.n_2 = self._n_2
        self.z_bigWheel = self._z_bigWheel
        self.z_smallWheel = self._z_smallWheel
        self.d_a1 = self._d_a1
        self.a_d = self._a_d
        self.u = self._u
        self.d_a2 = self._d_a2
        self.d_b1 = self._d_b1
        self.d_b2 = self._d_b2
        self.g_a = self._g_a
        self.p_i = self._p_i
        self.epsilon_alpha = self._epsilon_alpha
        self.x = self._x
        self.V = self._V
        self.z__1_g = self._z__1_g
        self.z_g = self._z_g
        self.d_r1 = self._d_r1
        self.d_r2 = self._d_r2
        self.alpha_r = self._alpha_r
        self.a = self._a
        self.k = self._k
        self.k__star = self._k__star  #Need to see how to write the k__star
        self.x_1 = self._x_1
        self.x_2 = self._x_2
        self.V_1 = self._V_1
        self.V_2 = self._V_2
        self.d_y = self._d_y
        self.a_a = self._a_a
        self.a_sp = self._a_sp
        self.e_y = self._e_y
        self.e = self._e
        self.Nu = self._Nu
        self.SigmaA_sti = self._SigmaA_sti
        self.Deltaj_ae = self._Deltaj_ae
        self.SigmaA_sni = self._SigmaA_sni
        self.beta = self._beta
        self.SigmaA_ste = self._SigmaA_ste
        self.Deltaj_ai = self._Deltaj_ai
        self.SigmaA_sne = self._SigmaA_sne
        self.j_tMax = self._j_tMax
        self.j_tMin = self._j_tMin
        self.A_a = self._A_a
        self.a_n = self._a_n
        self.z_n = self._z_n
        self.W_k = self._W_k
        self.j_a = self._j_a
        self.d_sp = self._d_sp
        self.s_a = self._s_a
        self.s_y = self._s_y
        self.epsilon_a = self._epsilon_a
        self.x_limit = self._x_limit
        self.i = self._i
        self.d_v12 = self._d_v12
        self.i_1 = self._i_1
        self.i_2 = self._i_2
        self.i_n = self._i_n
        self.u_1 = self._u_1
        self.u_2 = self._u_2
        self.u_n = self._u_n
        self.m__1_n = self._m__1_n
        self.d_shaft = self._d_shaft
        self.m__2_n = self._m__2_n
        self.m__3_n = self._m__3_n
        self.psi_d = self._psi_d
        self.sigma_FVLim1 = self._sigma_FVLim1
        self.T_1eq = self._T_1eq
        self.T_1 = self._T_1
        self.sigma_HLim = self._sigma_HLim
        self.T_1Nom = self._T_1Nom
        self.F_t1 = self._F_t1
        self.T_2Nom = self._T_2Nom
        self.F_t2 = self._F_t2
        self.F_t12 = self._F_t12
        self.F_bn12 = self._F_bn12
        self.T_12 = self._T_12
        self.d_r12 = self._d_r12
        self.F_r12 = self._F_r12
        self.F_a12 = self._F_a12
        self.K_v = self._K_v
        self.K_1 = self._K_1
        self.K_A = self._K_A
        self.b = self._b
        self.K_2 = self._K_2
        self.K_3 = self._K_3
        self.K_HBeta = self._K_HBeta
        self.K_VBeta = self._K_VBeta
        self.F_betaY = self._F_betaY
        self.F_m = self._F_m
        self.N_f = self._N_f
        self.f_as = self._f_as
        self.K__1 = self._K__1
        self.l = self._l
        self.s = self._s
        self.d_as = self._d_as
        self.f_ma = self._f_ma
        self.q_H = self._q_H
        self.F_betaX = self._F_betaX
        self.F_betaXMin = self._F_betaXMin
        self.y_beta = self._y_beta
        self.N_v = self._N_v
        self.h = self._h
        self.K_HAlpha = self._K_HAlpha
        self.K_VAlpha = self._K_VAlpha
        self.c_gama = self._c_gama
        self.f_pe = self._f_pe
        self.y_a = self._y_a
        self.F_tH = self._F_tH
        self.epsilon_gama = self._epsilon_gama
        self.K_VTot = self._K_VTot
        self.K_V = self._K_V
        self.K_VX = self._K_VX
        self.M = self._M
        self.W = self._W
        self.sigma_b = self._sigma_b
        self.alpha_Fin = self._alpha_Fin
        self.H_Fin = self._H_Fin
        self.s_Vn = self._s_Vn
        self.alpha_w = self._alpha_w
        self.Y_Va = self._Y_Va
        self.sigma_V0 = self._sigma_V0
        self.m_n = self._m_n
        self.Y_Ka = self._Y_Ka
        self.Y_epsilon = self._Y_epsilon
        self.Y_beta = self._Y_beta
        self.sigma_V012 = self._sigma_V012
        self.sigma_VG = self._sigma_VG
        self.sigma_VLim = self._sigma_VLim
        self.Y_ST = self._Y_ST
        self.Y_NT = self._Y_NT
        self.Y_deltaRelT = self._Y_deltaRelT
        self.Y_RRelT = self._Y_RRelT
        self.Y_X = self._Y_X
        self.S_V12 = self._S_V12
        self.sigma_VG12 = self._sigma_VG12
        self.sigma_V12 = self._sigma_V12
        self.S_VMin = self._S_VMin
        self.sigma_HMax = self._sigma_HMax
        self.sigma_max = self._sigma_max
        self.rho = self._rho
        self.E = self._E
        self.nu = self._nu
        self.alpha_y2 = self._alpha_y2
        self.alpha_y1 = self._alpha_y1
        self.rho_y = self._rho_y
        self.sigma_HY = self._sigma_HY
        self.sigma_HC = self._sigma_HC
        self.Z_H = self._Z_H
        self.Z_E = self._Z_E
        self.sigma_H0 = self._sigma_H0
        self.Z_epsilon = self._Z_epsilon
        self.Z_beta = self._Z_beta
        self.K_HTot = self._K_HTot
        self.Z_NT = self._Z_NT
        self.Z_L = self._Z_L
        self.Z_vir = self._Z_vir
        self.Z_R = self._Z_R
        self.Z_M = self._Z_M
        self.Z_X = self._Z_X
        self.sigma_HG12 = self._sigma_HG12
        self.S_HMin = self._S_HMin
        self.S_H12 = self._S_H12


    def calcValue(self, MyExpression, d=None , sigma_H=None, F=None , y_alpha=None ,p=None ,m=None ,F_t=None , f_HBeta=None ,alpha=None, alpha_sp=None , alpha_n=None ,z=None ,d_b=None ,p_b=None ,h_a=None
                  ,h_ap=None ,d_a=None ,h_v=None ,h_vp=None ,c=None ,d_v=None ,d_12=None ,z_12=None ,d_1=None ,d_2=None
                  ,z_1=None ,z_2=None ,omega_1=None ,omega_2=None ,n_1=None ,n_2=None ,z_bigWheel=None ,z_smallWheel=None
                  ,d_a1=None ,a_d=None ,u=None ,d_a2=None ,d_b1=None ,d_b2=None ,g_a=None ,p_i=None ,epsilon_alpha=None
                  ,x=None ,V=None ,z__1_g=None ,z_g=None ,d_r1=None ,d_r2=None ,alpha_r=None ,a=None ,k=None
                  ,k__star=None ,x_1=None ,x_2=None ,V_1=None ,V_2=None ,d_y=None ,a_a=None ,a_sp=None ,e_y=None ,e=None
                  ,Nu=None ,SigmaA_sti=None ,Deltaj_ae=None ,SigmaA_sni=None ,beta=None ,SigmaA_ste=None ,Deltaj_ai=None ,SigmaA_sne=None ,j_tMax=None
                  ,j_tMin=None ,A_a=None ,a_n=None ,z_n=None ,W_k=None ,j_a=None ,d_sp=None ,s_a=None ,s_y=None
                  ,epsilon_a=None ,x_limit=None ,i=None ,d_v12=None ,i_1=None ,i_2=None ,i_n=None ,u_1=None ,u_2=None
                  ,u_n=None ,m__1_n=None ,d_shaft=None ,m__2_n=None ,m__3_n=None ,psi_d=None ,sigma_FVLim1=None
                  ,T_1eq=None ,T_1=None ,sigma_HLim=None ,T_1Nom=None ,F_t1=None ,T_2Nom=None ,F_t2=None ,F_t12=None
                  ,F_bn12=None ,T_12=None ,d_r12=None ,F_r12=None ,F_a12=None ,K_v=None ,K_1=None ,K_A=None ,b=None
                  ,K_2=None ,K_3=None ,K_HBeta=None ,K_VBeta=None ,F_betaY=None ,F_m=None ,N_f=None ,f_as=None
                  ,K__1=None ,l=None ,s=None ,d_as=None ,f_ma=None ,q_H=None ,F_betaX=None ,F_betaXMin=None ,y_beta=None
                  ,N_v=None ,h=None ,K_HAlpha=None ,K_VAlpha=None ,c_gama=None ,f_pe=None ,y_a=None ,F_tH=None
                  ,epsilon_gama=None ,K_VTot=None ,K_V=None ,K_VX=None ,M=None ,W=None ,sigma_b=None ,alpha_Fin=None
                  ,H_Fin=None ,s_Vn=None ,alpha_w=None ,Y_Va=None ,sigma_V0=None ,m_n=None ,Y_Ka=None ,Y_epsilon=None
                  ,Y_beta=None ,sigma_V012=None ,sigma_VG=None ,sigma_VLim=None ,Y_ST=None ,Y_NT=None ,Y_deltaRelT=None
                  ,Y_RRelT=None ,Y_X=None ,S_V12=None ,sigma_VG12=None ,sigma_V12=None ,S_VMin=None ,sigma_HMax=None
                  ,sigma_max=None ,rho=None ,E=None ,nu=None ,alpha_y2=None ,alpha_y1=None ,rho_y=None ,sigma_HY=None
                  ,sigma_HC=None ,Z_H=None ,Z_E=None ,sigma_H0=None ,Z_epsilon=None ,Z_beta=None ,K_HTot=None ,Z_NT=None
                  ,Z_L=None ,Z_vir=None ,Z_R=None ,Z_M=None ,Z_X=None ,sigma_HG12=None ,S_HMin=None ,S_H12=None):

            """
            calculate specific values,
            use this function when evaluating for multiple values
            MyExpression should be the specific expression to evaluate
            """

            values = { self._d:(d if d is not None else self.d)\
                  ,self._p:(p if p is not None else self.p) \
                  , self._F: (F if F is not None else self.F) \
                  ,self._m:(m if m is not None else self.m) \
                  ,self._y_alpha:(y_alpha if y_alpha is not None else self.y_alpha) \
                  ,self._sigma_H:(sigma_H if sigma_H is not None else self.sigma_H)\
                  ,self._F_t:(F_t if F_t is not None else self.F_t)\
                  ,self._f_HBeta:(f_HBeta if f_HBeta is not None else self.f_HBeta)\
                  ,self._alpha:(alpha if alpha is not None else self.alpha) \
                  ,self._alpha_sp: (alpha_sp if alpha_sp is not None else self.alpha_sp) \
                  ,self._alpha_n: (alpha_n if alpha_n is not None else self.alpha_n) \
                  ,self._z:(z if z is not None else self.z)\
                  ,self._d_b:(d_b if d_b is not None else self.d_b)\
                  ,self._p_b:(p_b if p_b is not None else self.p_b)\
                  ,self._h_a:(h_a if h_a is not None else self.h_a)\
                  ,self._h_ap:(h_ap if h_ap is not None else self.h_ap)\
                  ,self._d_a:(d_a if d_a is not None else self.d_a)\
                  ,self._h_v:(h_v if h_v is not None else self.h_v)\
                  ,self._h_vp:(h_vp if h_vp is not None else self.h_vp)\
                  ,self._c:(c if c is not None else self.c)\
                  ,self._d_v:(d_v if d_v is not None else self.d_v)\
                  ,self._d_12:(d_12 if d_12 is not None else self.d_12)\
                  ,self._z_12:(z_12 if z_12 is not None else self.z_12)\
                  ,self._d_1:(d_1 if d_1 is not None else self.d_1)\
                  ,self._d_2:(d_2 if d_2 is not None else self.d_2)\
                  ,self._z_1:(z_1 if z_1 is not None else self.z_1)\
                  ,self._z_2:(z_2 if z_2 is not None else self.z_2)\
                  ,self._omega_1:(omega_1 if omega_1 is not None else self.omega_1)\
                  ,self._omega_2:(omega_2 if omega_2 is not None else self.omega_2)\
                  ,self._n_1:(n_1 if n_1 is not None else self.n_1)\
                  ,self._n_2:(n_2 if n_2 is not None else self.n_2)\
                  ,self._z_bigWheel:(z_bigWheel if z_bigWheel is not None else self.z_bigWheel)\
                  ,self._z_smallWheel:(z_smallWheel if z_smallWheel is not None else self.z_smallWheel)\
                  ,self._d_a1:(d_a1 if d_a1 is not None else self.d_a1)\
                  ,self._a_d:(a_d if a_d is not None else self.a_d)\
                  ,self._u:(u if u is not None else self.u)\
                  ,self._d_a2:(d_a2 if d_a2 is not None else self.d_a2)\
                  ,self._d_b1:(d_b1 if d_b1 is not None else self.d_b1)\
                  ,self._d_b2:(d_b2 if d_b2 is not None else self.d_b2)\
                  ,self._g_a:(g_a if g_a is not None else self.g_a)\
                  ,self._p_i:(p_i if p_i is not None else self.p_i)\
                  ,self._epsilon_alpha:(epsilon_alpha if epsilon_alpha is not None else self.epsilon_alpha)\
                  ,self._x:(x if x is not None else self.x)\
                  ,self._V:(V if V is not None else self.V)\
                  ,self._z__1_g:(z__1_g if z__1_g is not None else self.z__1_g)\
                  ,self._z_g:(z_g if z_g is not None else self.z_g)\
                  ,self._d_r1:(d_r1 if d_r1 is not None else self.d_r1)\
                  ,self._d_r2:(d_r2 if d_r2 is not None else self.d_r2)\
                  ,self._alpha_r:(alpha_r if alpha_r is not None else self.alpha_r)\
                  ,self._a:(a if a is not None else self.a)\
                  ,self._k:(k if k is not None else self.k)\
                  ,self._k__star:(k__star if k__star is not None else self.k__star)\
                  ,self._x_1:(x_1 if x_1 is not None else self.x_1)\
                  ,self._x_2:(x_2 if x_2 is not None else self.x_2)\
                  ,self._V_1:(V_1 if V_1 is not None else self.V_1)\
                  ,self._V_2:(V_2 if V_2 is not None else self.V_2)\
                  ,self._d_y:(d_y if d_y is not None else self.d_y)\
                  ,self._a_a:(a_a if a_a is not None else self.a_a)\
                  ,self._a_sp:(a_sp if a_sp is not None else self.a_sp)\
                  ,self._e_y:(e_y if e_y is not None else self.e_y)\
                  ,self._e:(e if e is not None else self.e)\
                  ,self._Nu:(Nu if Nu is not None else self.Nu)\
                  ,self._SigmaA_sti:(SigmaA_sti if SigmaA_sti is not None else self.SigmaA_sti)\
                  ,self._Deltaj_ae:(Deltaj_ae if Deltaj_ae is not None else self.Deltaj_ae)\
                  ,self._SigmaA_sni:(SigmaA_sni if SigmaA_sni is not None else self.SigmaA_sni)\
                  ,self._beta:(beta if beta is not None else self.beta)\
                  ,self._SigmaA_ste:(SigmaA_ste if SigmaA_ste is not None else self.SigmaA_ste)\
                  ,self._Deltaj_ai:(Deltaj_ai if Deltaj_ai is not None else self.Deltaj_ai)\
                  ,self._SigmaA_sne:(SigmaA_sne if SigmaA_sne is not None else self.SigmaA_sne)\
                  ,self._j_tMax:(j_tMax if j_tMax is not None else self.j_tMax)\
                  ,self._j_tMin:(j_tMin if j_tMin is not None else self.j_tMin)\
                  ,self._A_a:(A_a if A_a is not None else self.A_a)\
                  ,self._a_n:(a_n if a_n is not None else self.a_n)\
                  ,self._z_n:(z_n if z_n is not None else self.z_n)\
                  ,self._W_k:(W_k if W_k is not None else self.W_k)\
                  ,self._j_a:(j_a if j_a is not None else self.j_a)\
                  ,self._d_sp:(d_sp if d_sp is not None else self.d_sp)\
                  ,self._s_a:(s_a if s_a is not None else self.s_a)\
                  ,self._s_y:(s_y if s_y is not None else self.s_y)\
                  ,self._epsilon_a:(epsilon_a if epsilon_a is not None else self.epsilon_a)\
                  ,self._x_limit:(x_limit if x_limit is not None else self.x_limit)\
                  ,self._i:(i if i is not None else self.i)\
                  ,self._d_v12:(d_v12 if d_v12 is not None else self.d_v12)\
                  ,self._i_1:(i_1 if i_1 is not None else self.i_1)\
                  ,self._i_2:(i_2 if i_2 is not None else self.i_2)\
                  ,self._i_n:(i_n if i_n is not None else self.i_n)\
                  ,self._u_1:(u_1 if u_1 is not None else self.u_1)\
                  ,self._u_2:(u_2 if u_2 is not None else self.u_2)\
                  ,self._u_n:(u_n if u_n is not None else self.u_n)\
                  ,self._m__1_n:(m__1_n if m__1_n is not None else self.m__1_n)\
                  ,self._d_shaft:(d_shaft if d_shaft is not None else self.d_shaft)\
                  ,self._m__2_n:(m__2_n if m__2_n is not None else self.m__2_n)\
                  ,self._m__3_n:(m__3_n if m__3_n is not None else self.m__3_n)\
                  ,self._psi_d:(psi_d if psi_d is not None else self.psi_d)\
                  ,self._sigma_FVLim1:(sigma_FVLim1 if sigma_FVLim1 is not None else self.sigma_FVLim1)\
                  ,self._T_1eq:(T_1eq if T_1eq is not None else self.T_1eq)\
                  ,self._T_1:(T_1 if T_1 is not None else self.T_1)\
                  ,self._sigma_HLim:(sigma_HLim if sigma_HLim is not None else self.sigma_HLim)\
                  ,self._T_1Nom:(T_1Nom if T_1Nom is not None else self.T_1Nom)\
                  ,self._F_t1:(F_t1 if F_t1 is not None else self.F_t1)\
                  ,self._T_2Nom:(T_2Nom if T_2Nom is not None else self.T_2Nom)\
                  ,self._F_t2:(F_t2 if F_t2 is not None else self.F_t2)\
                  ,self._F_t12:(F_t12 if F_t12 is not None else self.F_t12)\
                  ,self._F_bn12:(F_bn12 if F_bn12 is not None else self.F_bn12)\
                  ,self._T_12:(T_12 if T_12 is not None else self.T_12)\
                  ,self._d_r12:(d_r12 if d_r12 is not None else self.d_r12)\
                  ,self._F_r12:(F_r12 if F_r12 is not None else self.F_r12)\
                  ,self._F_a12:(F_a12 if F_a12 is not None else self.F_a12)\
                  ,self._K_v:(K_v if K_v is not None else self.K_v)\
                  ,self._K_1:(K_1 if K_1 is not None else self.K_1)\
                  ,self._K_A:(K_A if K_A is not None else self.K_A)\
                  ,self._b:(b if b is not None else self.b)\
                  ,self._K_2:(K_2 if K_2 is not None else self.K_2)\
                  ,self._K_3:(K_3 if K_3 is not None else self.K_3)\
                  ,self._K_HBeta:(K_HBeta if K_HBeta is not None else self.K_HBeta)\
                  ,self._K_VBeta:(K_VBeta if K_VBeta is not None else self.K_VBeta)\
                  ,self._F_betaY:(F_betaY if F_betaY is not None else self.F_betaY)\
                  ,self._F_m:(F_m if F_m is not None else self.F_m)\
                  ,self._N_f:(N_f if N_f is not None else self.N_f)\
                  ,self._f_as:(f_as if f_as is not None else self.f_as)\
                  ,self._K__1:(K__1 if K__1 is not None else self.K__1)\
                  ,self._l:(l if l is not None else self.l)\
                  ,self._s:(s if s is not None else self.s)\
                  ,self._d_as:(d_as if d_as is not None else self.d_as)\
                  ,self._f_ma:(f_ma if f_ma is not None else self.f_ma)\
                  ,self._q_H:(q_H if q_H is not None else self.q_H)\
                  ,self._F_betaX:(F_betaX if F_betaX is not None else self.F_betaX)\
                  ,self._F_betaXMin:(F_betaXMin if F_betaXMin is not None else self.F_betaXMin)\
                  ,self._y_beta:(y_beta if y_beta is not None else self.y_beta)\
                  ,self._N_v:(N_v if N_v is not None else self.N_v)\
                  ,self._h:(h if h is not None else self.h)\
                  ,self._K_HAlpha:(K_HAlpha if K_HAlpha is not None else self.K_HAlpha)\
                  ,self._K_VAlpha:(K_VAlpha if K_VAlpha is not None else self.K_VAlpha)\
                  ,self._c_gama:(c_gama if c_gama is not None else self.c_gama)\
                  ,self._f_pe:(f_pe if f_pe is not None else self.f_pe)\
                  ,self._y_a:(y_a if y_a is not None else self.y_a)\
                  ,self._F_tH:(F_tH if F_tH is not None else self.F_tH)\
                  ,self._epsilon_gama:(epsilon_gama if epsilon_gama is not None else self.epsilon_gama)\
                  ,self._K_VTot:(K_VTot if K_VTot is not None else self.K_VTot)\
                  ,self._K_V:(K_V if K_V is not None else self.K_V)\
                  ,self._K_VX:(K_VX if K_VX is not None else self.K_VX)\
                  ,self._M:(M if M is not None else self.M)\
                  ,self._W:(W if W is not None else self.W)\
                  ,self._sigma_b:(sigma_b if sigma_b is not None else self.sigma_b)\
                  ,self._alpha_Fin:(alpha_Fin if alpha_Fin is not None else self.alpha_Fin)\
                  ,self._H_Fin:(H_Fin if H_Fin is not None else self.H_Fin)\
                  ,self._s_Vn:(s_Vn if s_Vn is not None else self.s_Vn)\
                  ,self._alpha_w:(alpha_w if alpha_w is not None else self.alpha_w)\
                  ,self._Y_Va:(Y_Va if Y_Va is not None else self.Y_Va)\
                  ,self._sigma_V0:(sigma_V0 if sigma_V0 is not None else self.sigma_V0)\
                  ,self._m_n:(m_n if m_n is not None else self.m_n)\
                  ,self._Y_Ka:(Y_Ka if Y_Ka is not None else self.Y_Ka)\
                  ,self._Y_epsilon:(Y_epsilon if Y_epsilon is not None else self.Y_epsilon)\
                  ,self._Y_beta:(Y_beta if Y_beta is not None else self.Y_beta)\
                  ,self._sigma_V012:(sigma_V012 if sigma_V012 is not None else self.sigma_V012)\
                  ,self._sigma_VG:(sigma_VG if sigma_VG is not None else self.sigma_VG)\
                  ,self._sigma_VLim:(sigma_VLim if sigma_VLim is not None else self.sigma_VLim)\
                  ,self._Y_ST:(Y_ST if Y_ST is not None else self.Y_ST)\
                  ,self._Y_NT:(Y_NT if Y_NT is not None else self.Y_NT)\
                  ,self._Y_deltaRelT:(Y_deltaRelT if Y_deltaRelT is not None else self.Y_deltaRelT)\
                  ,self._Y_RRelT:(Y_RRelT if Y_RRelT is not None else self.Y_RRelT)\
                  ,self._Y_X:(Y_X if Y_X is not None else self.Y_X)\
                  ,self._S_V12:(S_V12 if S_V12 is not None else self.S_V12)\
                  ,self._sigma_VG12:(sigma_VG12 if sigma_VG12 is not None else self.sigma_VG12)\
                  ,self._sigma_V12:(sigma_V12 if sigma_V12 is not None else self.sigma_V12)\
                  ,self._S_VMin:(S_VMin if S_VMin is not None else self.S_VMin)\
                  ,self._sigma_HMax:(sigma_HMax if sigma_HMax is not None else self.sigma_HMax)\
                  ,self._sigma_max:(sigma_max if sigma_max is not None else self.sigma_max)\
                  ,self._rho:(rho if rho is not None else self.rho)\
                  ,self._E:(E if E is not None else self.E)\
                  ,self._nu:(nu if nu is not None else self.nu)\
                  ,self._alpha_y2:(alpha_y2 if alpha_y2 is not None else self.alpha_y2)\
                  ,self._alpha_y1:(alpha_y1 if alpha_y1 is not None else self.alpha_y1)\
                  ,self._rho_y:(rho_y if rho_y is not None else self.rho_y)\
                  ,self._sigma_HY:(sigma_HY if sigma_HY is not None else self.sigma_HY)\
                  ,self._sigma_HC:(sigma_HC if sigma_HC is not None else self.sigma_HC)\
                  ,self._Z_H:(Z_H if Z_H is not None else self.Z_H)\
                  ,self._Z_E:(Z_E if Z_E is not None else self.Z_E)\
                  ,self._sigma_H0:(sigma_H0 if sigma_H0 is not None else self.sigma_H0)\
                  ,self._Z_epsilon:(Z_epsilon if Z_epsilon is not None else self.Z_epsilon)\
                  ,self._Z_beta:(Z_beta if Z_beta is not None else self.Z_beta)\
                  ,self._K_HTot:(K_HTot if K_HTot is not None else self.K_HTot)\
                  ,self._Z_NT:(Z_NT if Z_NT is not None else self.Z_NT)\
                  ,self._Z_L:(Z_L if Z_L is not None else self.Z_L)\
                  ,self._Z_vir:(Z_vir if Z_vir is not None else self.Z_vir)\
                  ,self._Z_R:(Z_R if Z_R is not None else self.Z_R)\
                  ,self._Z_M:(Z_M if Z_M is not None else self.Z_M)\
                  ,self._Z_X:(Z_X if Z_X is not None else self.Z_X)\
                  ,self._sigma_HG12:(sigma_HG12 if sigma_HG12 is not None else self.sigma_HG12)\
                  ,self._S_HMin:(S_HMin if S_HMin is not None else self.S_HMin)\
                  ,self._S_H12:(S_H12 if S_H12 is not None else self.S_H12)\
\
                }

            r = MyExpression.evalf(subs=values)
            return r

    def ReOrderEquation(self, Lhand, ExpIn, Var2Ext):
        """
        Lhand: a text with the symbol on the left hand side, written as a text e.g. 'F_t'
        ExpIn: the symbolic expression for the value on the left had side
        Var2Ext: a text with the name of the symbol to be extracted
        """
        # from the expression, create an equation
        Eq2Use = sp.Eq(sp.symbols(Lhand), ExpIn)
        # solve the equation for a given symbol
        Exp_result = sp.solve(Eq2Use, sp.symbols(Var2Ext))
        if len(Exp_result) != 1:
            raise Warning("!!! multiple symbolic solutions found !!! " + str(len(Exp_result)) + " answers found")
        else:
            return Exp_result[0]

    def MyHelp(self, Expression):
        display(Expression)
        for tt in Expression.free_symbols: print(self.listOfSymbols[tt])

    def inv(self, angle):
        """ inv(alpha) = tan(alpha) - alpha"""
        p_gem = sp.tan(angle) - angle
        return p_gem

    def E21_1A_PitchCircleDiameter(self):
        """ d = 2p/pi """
        p_gem = 2*self.p/sp.pi
        return p_gem

    def E21_1B_PitchCircleDiameter(self):
        """ d = z* m"""
        p_gem = self.z * self.m
        return p_gem

    def E21_2A_BaseCircleDiameter(self):
        """ d_b = d * cos(alpha) """
        p_gem = self.d * sp.cos(self.alpha)
        return p_gem

    def E21_2B_BaseCircleDiameter(self):
        """ d_b = z * m * cos(alpha)"""
        p_gem = self.z * self.m * sp.cos(self.alpha)
        return p_gem

    def E21_3A_PerimeterBasePitch(self):
        """ p_b = d_b * pi / z"""
        p_gem = self.d_b * sp.pi / self.z
        return p_gem

    def E21_3B_PerimeterBasePitch(self):
        """ p_b = p * cos(alpha)"""
        p_gem = self.p * sp.cos(self.alpha)
        return p_gem

    def E21_4A_PitchOnLineOfContact(self):
        """ P_i = P_b = p * cos(alpha)"""
        p_gem = self.p * sp.cos(self.alpha)
        return p_gem

    def E21_4b_PitchOnLineOfContact(self):
        """ P_i = pi * m * cos(alpha)"""
        p_gem = sp.pi * self.m * sp.cos(self.alpha)
        return p_gem

    def E21_5A_ToothDimension(self):
        """ h_a = h_ap = m"""
        return self.m

    def E21_5B_ToothDimensiosn(self):
        """ h_a = 0.5(d_a - d)"""
        p_gem = 0.5*(self.d_a - self.d)
        return p_gem

    def E21_5CToothDimension(self):
        """ h_v = h_vp = m + c"""
        p_gem = self.m + self.c
        return p_gem
    def E21_5D_ToothDimension(self):
        """ h_v = 0.5(d - d_v_"""
        p_gem = 0.5*(self.d - self.d_v)
        return p_gem

    def E21_5EToothDimension(self):
        """ h = h_a + h_v = 2m+c"""
        p_gem = 2*self.m + self.c
        return p_gem

    def E21_5F_ToothDimension(self):
        """ h = 0.5(d_a - d_v_"""
        p_gem = 0.5*(self.d_a - self.d_v)
        return p_gem

    def E21_6A_PitchCircleDiameter(self):
        """ d_a12 = d_12 + 2*h_a"""
        p_gem = self.d_12 + 2 * self.h_a
        return p_gem

    def E21_6B_PitchCircleDiameter(self):
        """ d_a12 = m(z_12 + 2)"""
        p_gem = self.m*(self.z_12 + 2)
        return p_gem

    def E21_7A_DedendumCircleDiameters(self):
        """ d_v12 = d_12 + 2"""
        p_gem = self.d_12 + 2
        return p_gem

    def E21_7B_PitchCircleDiameter(self):
        """ d_v12 = m(z_12 + 2.5)"""
        p_gem = self.m*(self.z_12 + 2.5)
        return p_gem

    def E21_8A_ZeroProfileShiftCenterDistance(self):
        """ a_d = (d_1 + d_2)/2"""
        p_gem = (self.d_1 + self.d_2) / 2
        return p_gem

    def E21_8B_ZeroProfileShiftCenterDistance(self):
        """ a_d = m/2 * (z_1 + z_2)"""
        p_gem = (self.m / 2) * (self.z_1 + self.z_2)
        return p_gem

    def E21_9A_Transmission(self): #Not clear about the name
        """i = omega_1/omega_2"""
        p_gem = self.omega_1 / self.omega_2
        return p_gem

    def E21_9B_Transmission(self):
        """i = n_1/n_2"""
        p_gem = self.n_1 / self.n_2
        return p_gem

    def E21_9C_Transmission(self):
        """i = d_2/d_1"""
        p_gem = self.d_2 / self.d_1
        return p_gem

    def E21_9D_Transmission(self):
        """i = z_2/z_1"""
        p_gem = self.z_2 / self.z_1
        return p_gem
    
    def E21_10A_ToothRation(self):
        """ u = z_bigWheel / z_smallWheel"""
        p_gem = self.z_bigWheel / self.z_smallWheel
        return p_gem

    def E21_10B_ToothRatio(self):
        """ u = z_2 / z_1"""
        p_gem = self.z_2 / self.z_1
        return p_gem

    def E21_11A_PitchCircleDiameterPinion1(self):
        """ d_1 = m*z_1"""
        p_gem = self.m * self.z_1
        return p_gem

    def E21_11B_PitchCircleDiameterPinion1(self):
        """ d_1 = d_a1 - 2*m"""
        p_gem = self.d_a1 - 2* self.m
        return p_gem

    def E21_11C_PitchCircleDiameterPinion1(self):
        """ d_1 = (z_1 * d_a1) / (z_1 +2)"""
        p_gem = (self.z_1 * self.d_a1) / (self.z_1 + 2)
        return p_gem

    def E21_11D_PitchCircleDiameterPinion1(self):
        """ d_1 = 2a_d / (1+u)"""
        p_gem = 2 * self.a_d / (1 + self.u)
        return p_gem

    def E21_11E_PitchCircleDiameterWheel2(self):
        """ d_2 = m*z_2"""
        p_gem = self.m * self.z_2
        return p_gem

    def E21_11F_PitchCircleDiameterWheel2(self):
        """ d_2 = d_a2 - 2*m"""
        p_gem = self.d_a2 - 2* self.m
        return p_gem

    def E21_11G_PitchCircleDiameterWheel2(self):
        """ d_2 = (z_2 * d_a2) / (z_2 +2)"""
        p_gem = (self.z_2 * self.d_a2) / (self.z_2 + 2)
        return p_gem

    def E21_11H_PitchCircleDiameterWheel2(self):
        """ d_1 = 2* a_d * o / (1+u) with o = i"""
        p_gem = 2 * self.a_d * self.i / (1 + self.u)
        return p_gem

    def E21_12_EngagementPath(self):
        """ g_a = 0.5 * (sqrt(d_a1**2-d_b1**2) + z_2/|z_2| * sqrt(d_a2**2 - d_b2**2) - a_d*sin(alpha)"""
        p_gem = 0.5 * (sp.sqrt(self.d_a1**2 - self.d_b1**2) + (self.z_2 / abs(self.z_2)) * sp.sqrt(self.d_a2**2 - self.d_b2**2)) - self.a_d * sp.sin(self.alpha)
        return p_gem

    def E21_13A_EngagementQuotient(self):
        """ epsilon_a = g_a / p_i"""
        p_gem = self.g_a / self.p_i
        return p_gem

    def E_21_13B_EngagementQuotient(self):
        """ epsilon_a = (0.5 * (sqrt(d_a1**2-d_b1**2) + z_2/|z_2| * sqrt(d_a2**2 - d_b2**2) - a_d*sin(alpha)) / (pi * m * cos(alpha)"""
        p_gem = (0.5 * (sp.sqrt(self.d_a1 ** 2 - self.d_b1 ** 2) + (self.z_2 / abs(self.z_2)) * sp.sqrt(
            self.d_a2 ** 2 - self.d_b2 ** 2)) - self.a_d * sp.sin(self.alpha)) / (sp.pi * self.m * sp.cos(self.alpha))
        return p_gem

    def E21_14_TheoreticalNumberOfTeeth(self):
        """ z_g 2 / sin(alpha)**2"""
        p_gem = 2 / (sp.sin(self.alpha) * sp.sin(self.alpha))
        return p_gem

    def E21_15_ProfileShift(self):
        """ V = x*m"""
        p_gem = self.x * self.m
        return p_gem

    def E21_16A_ProfileShiftFactor(self):
        """ x_limit = (z__1_g - z)/z_g"""
        p_gem = (self.z__1_g - self.z) / self.z_g
        return p_gem

    def E21_16B_ProfileShiftFactor(self):
        """ x_limit = (14 - z)/17"""
        p_gem = (14 - self.z) / 17
        return p_gem

    def E21_17A_NominalSizeOfToothThickness(self):
        """ s = p/2 + 2*V*taN(alpha)"""
        p_gem = self.p/2 + 2 * self.V * sp.tan(self.alpha)
        return p_gem

    def E21_17B_NominalSizeOfToothThickness(self):
        """ s = m*(pi/2 + 2 * x * tan(alpha)"""
        p_gem = self.m*(sp.pi / 2 + 2 * self.x * sp.tan(self.alpha))
        return p_gem

    def E21_18A_ToothSpace(self):
        """ e = p/2 + 2*V*taN(alpha)"""
        p_gem = self.p / 2 + 2 * self.V * sp.tan(self.alpha)
        return p_gem

    def E21_18B_ToothSpace(self):
        """ e = m*(pi/2 + 2 * x * tan(alpha)"""
        p_gem = self.m*(sp.pi / 2 + 2 * self.x * sp.tan(self.alpha))
        return p_gem

    def E21_19A_RollerPressureAngle(self):
        """ a = ((d_r1 + d_r2) / 2)"""
        p_gem = (self.d_r1 + self.d_r2) /2
        return p_gem

    def E21_19B_RollerPressureAngle(self):
        """ a = ((d_1 + d_2) / 2) * cos(alpha)/cos(alpha_r)"""
        p_gem = ((self.d_1 + self.d_2) / 2) * sp.cos(self.alpha) / sp.cos(self.alpha_r)
        return p_gem

    def E21_19C_RollerPressureAngle(self):
        """ a = a_d * cos(alpha)/cos(alpha_r)"""
        p_gem = self.a_d * sp.cos(self.alpha) / sp.cos(self.alpha_r)
        return p_gem

    def E21_20_ShaftShiftFactor(self):
        """ y = 0.5 * (z_1 + z_2) * [cos(alpha)/cos(alpha_r) -1]"""
        p_gem = 0.5 * (self.z_1 + self.z_2) * (sp.cos(self.alpha) / sp.cos(self.alpha_r) -1)
        return p_gem

    def E21_21_RollPressureAngle(self):
        """ alpha_r = arccos(a_d * cos(alpha) / a"""
        p_gem = sp.acos(self.a_d * sp.cos(self.alpha) / self.a)
        return p_gem

    def E21_22AA_OperatingRollingCircleDiameter(self):
        """ d_r1 = d_1 * cos(alpha) / cos(alpha_r)"""
        p_gem = self.d_1 * sp.cos(self.alpha) / sp.cos(self.alpha_r)
        return p_gem

    def E21_22AB_OperatingRollingCircleDiameter(self):
        """ d_r1 = 2*a / (1+u)"""
        p_gem = 2 * self.a / (1 + self.u)
        return p_gem

    def E21_22AC_OperatingRollingCircleDiameter(self):
        """ d_r1 = 2* z_1 * a / (z_1 + z_2)"""
        p_gem = 2 * self.z_1 * self.a / (self.z_1 + self.z_2)
        return p_gem

    def E21_22BA_OperatingRollingCircleDiameter(self):
        """ d_r2 = d_2 * cos(alpha) / cos(alpha_r)"""
        p_gem = self.d_2 * sp.cos(self.alpha) / sp.cos(self.alpha_r)
        return p_gem

    def E21_22BB_OperatingRollingCircleDiameter(self):
        """ d_r2 = 2*a - d_r1"""
        p_gem = 2 * self.a - self.d_r1
        return p_gem

    def E21_22BC_OperatingRollingCircleDiameter(self):
        """ d_r2 = 2*a*u / (1+u)"""
        p_gem = 2 * self.a * self.u / (1 + self.u)
        return p_gem

    def E21_22BD_OperatingRollingCircleDiameter(self):
        """ d_r2 = 2* z_2 * a / (z_1 + z_2)"""
        p_gem = 2 * self.z_2 * self.a / (self.z_1 + self.z_2)
        return p_gem

    def E21_23A_AddendumFactor(self):
        """ k = k__star * m"""
        p_gem = self.k__star * self.m
        return p_gem

    def E21_23B_AddendumFactor(self):
        """ k = a - a_d - m*(x_1 + x_2)"""
        p_gem = self.a - self.a_d - self.m * (self.x_1 + self.x_2)
        return p_gem

    def E21_24A_TopCircleDiameter(self):
        """ d_a1 = d_1 + 2* m + 2*V_1 + 2*k"""
        p_gem = self.d_1 + 2 * self.m + 2 * self.V_1 + 2 * self.k
        return p_gem

    def E21_24B_TopCircleDiameter(self):
        """ d_a2 = d_2 + 2(m + V_2 = K)"""
        p_gem = self.d_2 + 2 * (self.m + self.V_2 + self.k)
        return p_gem

    def E21_25A_DedendumCicleDiameter(self):
        """ d_v = d - 2 * h_v + 2* nu"""
        p_gem = self.d - 2 * self.h_v + 2 * self.nu
        return p_gem

    def E21_25B_DedendumCicleDiameter(self):
        """ d_v = d - 2[m + c - V]"""
        p_gem = self.d - 2 * (self.m + self.c - self.V)
        return p_gem

    def E21_26_EngagementQuotient(self):
        """ epsilon_a = (0.5 * (sqrt(d_a1**2 - d_b1**2) + z_2 / abs(z_2) * sqrt(d_a2**2 - d_b2**2)) - a * sin(alpha_r) / (pi * m * cos(alpha)) """
        p_gem = (0.5 * (sp.sqrt(self.d_a1 ** 2 - self.d_b1 ** 2) + (self.z_2 / abs(self.z_2)) * sp.sqrt(self.d_a2 ** 2 - self.d_b2 ** 2)) - self.a * sp.sin(self.alpha_r)) / (sp.pi * self.m * sp.cos(self.alpha))
        return p_gem

    def E21_27A_NominalToothThickness(self):
        """ s_y = d_y * ((pi + 4 * x * tan(alpha) / (2 * z) + inv(alpha) - inv(alpha_y))"""
        p_gem = self.d_y * ((sp.pi + 4 * self.x * sp.tan(self.alpha) / (2 * self.z)) + self.inv(self.alpha) - self.inv(self.alpha_r))
        return p_gem

    def E21_27B_NominalToothThickness(self):
        """ s_y = d_y * (s/d + inv(alpha) - inv(alpha_r)"""
        p_gem = self.d_y * (self.s / self.d + self.inv(self.alpha) - self.inv(self.alpha_r))
        return p_gem

    def E21_28_ToothThicknessTopCircle(self):
        """ s_a = d_a * (s/d + inv(alpha) - inv(alpha_r)"""
        p_gem = self.d_a * (self.s / self.d + self.inv(self.alpha) - self.inv(self.alpha_r))
        return  p_gem

    def E21_29_DiameterWhereToothSharpens(self):
        """ d_sp = d * cos(alpha) / cos(alpha_sp)"""
        p_gem = self.d  * sp.cos(self.alpha) / sp.cos(self.alpha_sp)
        return p_gem

    def E21_30A_ToothSpace(self):
        """ e_y = d_y * ((pi - 4 * x * tan(alpha))/ (2*z) - inv(alpha) + inv(alpha_r)"""
        p_gem = self.d_y * ((sp.pi - 4 * self.x * sp.tan(self.alpha)) / (2 * self.z) - self.inv(self.alpha) + self.inv(self.alpha_r))
        return p_gem

    def E21_30B_ToothSpace(self):
        """ e_y = d_y - (e/d - inv(alpha) + inv(alpha_r))"""
        p_gem = self.d_y - (self.e / self.d - self.inv(self.alpha) + self.inv(self.alpha_r))
        return p_gem

    def E21_31_InvAlpha_r(self):
        """inv(alpha_r) = 2 * (x_1 + x_2) / (z_1 + z_2) * tan(alpha) + inv(alpha)"""
        p_gem = 2 * (self.x_1 + self.x_2) / (self.z_1 + self.z_2) * sp.tan(self.alpha) + self.inv(self.alpha)
        return p_gem

    def E21_32A_SumOfProfileShiftFactors(self):
        """ Sigma (x) = x_1 + x_2 """
        p_gem = self.x_1 + self.x_2
        return p_gem

    def E21_32B_SumOfProfileShiftFactors(self):
        """ Sigma(x) = (inv(alpha_r) - inv(alpha)) / (2 * tan(alpha) * (z_1 + z_2)"""
        p_gem = (self.inv((self.alpha_r) - self.inv(self.alpha)) / (2 * sp.tan(self.alpha) * (self.z_1 + self.z_2)))
        return p_gem

    def E21_33_ProfileShiftFactor(self):
        """ x_1 = (x_1 + x_2) / 2 + (0.5 - (x_1 - x_2) / 2) * log(u) / log(z_1 * z_2 / 100)"""
        p_gem = (self.x_1 + self.x_2) / 2 + (0.5 - (self.x_1 - self.x_2) / 2) * sp.log(self.u) / sp.log(self.z_1 * self.z_2 / 100)
        return p_gem

    def E21_58AA_MaxTheoreticalRadialPlay(self):
        """ j_tMax = -SigmaA_sti +_Deltaj_ae"""
        p_gem = -1 * self.SigmaA_sti + self.Deltaj_ae
        return p_gem

    def E21_58AB_MaxTheoreticalRadialPlay(self):
        """ j_tMax = -(SigmaA_sni / cos(beta)) + Deltaj_ae"""
        p_gem = -1* (self.SigmaA_sni / sp.cos(self.beta)) + self.Deltaj_ae
        return p_gem

    def E21_58BA_MinTheoreticalRadialPlay(self):
        """ j_tMin = -SigmaA_ste +_Deltaj_ai"""
        p_gem = -1 * self.SigmaA_ste + self.Deltaj_ai
        return p_gem

    def E21_58BB_MinTheoreticalRadialPlay(self):
        """ j_tMin = -(SigmaA_sne / cos(beta)) + Deltaj_ai"""
        p_gem = -1 * (self.SigmaA_sne / sp.cos(self.beta)) + self.Deltaj_ai
        return p_gem

    def E21_59_ChangeInPlay(self):
        """ Delataj_a = 2 * A_a * tan(alpha_n) / cos(beta)"""
        p_gem = 2 * self.A_a * sp.tan(self.alpha_n) / sp.cos(self.beta)
        return p_gem

    def E21_60_ToothWidth(self):
        """ W_k = m_n * cos(alpha_n) * [(k-0.5) + 2 * x * m_n * sin(alpha_n)"""
        p_gem = self.m_n * sp.cos(self.alpha_n) * ((self.k - 0.5) + 2 * self.x * self.m_n * sp.sin(self.alpha_n))
        return p_gem

    def E21_61_NumberOfTeethForMeasurement(self): # not clear on name for function
        """ k = z_n * alpha_n / 180 + 0.5"""
        p_gem = self.z_n * self.alpha_n / 180 + 0.5
        return p_gem

    def E21_62A_TotalGearRation(self): # The function is a product of 'n' terms. not sure how to represent in code form
        """ i = i_1 * i_2 * ... * i_n"""
        p_gem = self.i_1 * self.i_2 * self.i_n
        return p_gem

    def E21_62B_TotalGearRation(self):  # The function is a product of 'n' terms. not sure how to represent in code form
        """ u = u_1 * u_2 * ... * u_n"""
        p_gem = self.u_1 * self.u_2 * self.u_n
        return p_gem

    def E21_63A_ModulusForPinionOnShaft(self):
        """ m__1_n = (1.8 * d_shaft * cos(beta))/(z_1 - 2.5)"""
        p_gem = (1.8 * self.d_shaft * sp.cos(self.beta)) / (self.z_1 - 2.5)
        return p_gem

    def E21_63B_ModulusForPinionShaft(self):
        """ m__1_n = (1.1 * d_shaft * cos(beta)) / (z_1 - 2.5)"""
        p_gem = (1.1 * self.d_shaft * sp.cos(self.beta)) / (self.z_1 - 2.5)
        return p_gem

    def E21_64_ModulusForPinionGearWithDistanceAToShaft(self):
        """ m__2_n = (2 * a * cos(beta)) / (1 + i - z_i)"""
        p_gem = (2 * self.a * sp.cos(self.beta)) / (1 + self.i - self.z_1)
        return p_gem

    def E21_65A_ModulusForCylindricalGearsWithHardenedFlanks(self):
        """ m__2_n = 1.85 * (((T_1eq * cos**2(beta)) / (z_1**2 * psi_d * sigma_(F)Vlim1))**(1/3) """
        p_gem = 1.85 * ((self.T_1eq * sp.cos(self.beta)**2) / (self.z_1 ** 2 * self.psi_d * self.sigma_FVLim1)) ** (1/3)
        return p_gem

    def E21_65B_ModulusForCylindricalGearsUnhardenedAndUntampered(self):
        """ m__3_n = (95 * cos(beta)) / z_1 *((T_1 * (u + 1)) / (psi_d * siga_HLim**2 * u))**(1/3)"""
        p_gem = (95 * sp.cos(self.beta)) / self.z_1 * ((self.T_1 * (self.u +1)) / (self.psi_d * self.sigma_HLim**2 * self.u))**(1/3)
        return p_gem

    def E21_66_NominalTorque(self):
        """ T_1Nom = F_t1 * d_r1 / 2"""
        p_gem = self.F_t1 * self.d_r1 / 2
        return p_gem

    def E21_67A_NominalPeripheralForce(self):
        """ F_t1,2 = F_bn1,2 * cos(alpha_r)"""
        p_gem = self.F_bn12 * sp.cos(self.alpha_r)
        return p_gem

    def E21_67B_NominalPeripheralForce(self): # in equation in book they use the notation of T_1,2 to refer to different possible circles from my understanding. I used the variable refreing to a specific circle in the calculations.
        """ F_t1,2 = 2 * T_1,2 / d_r12"""
        p_gem = 2 * self.T_1 / self.d_r1
        return p_gem

    def E21_68_ToothNormalForce(self):
        """ F_bn1,2 = F_t1,2 / cos(alpha_r)"""
        p_gem = self.F_t1 / sp.cos(self.alpha_r)
        return p_gem

    def E21_69_RadialForces(self):
        """ F_r1,2 = F_t1,2 * tan(alpha_r)"""
        p_gem = self.F_t1 * sp.tan(self.alpha_r)
        return p_gem

    def E21_70_NominalTransversalForces(self):
        """ F_t1,2 = 2 * T_nom1,2 / d_r1,2"""
        p_gem = 2 * self.T_1Nom / self.d_r1
        return p_gem

    def E21_71_RadialForce(self):
        """ F_r1,2 = F_t1,2 * tan(alpha_n) / cos(beta)"""
        p_gem = self.F_t1 * sp.tan(self.alpha_n) / sp.cos(self.beta)
        return p_gem

    def E21_72_AxialForces(self):
        """ F_a1,2 = F_t1,2 * tan(beta)"""
        p_gem = self.F_t1 * sp.tan(self.beta)
        return p_gem

    def E21_73_DynamicFactor(self):
        """ K_v = 1 + ( K_1 / (K_A * (F_t/b)) + K_2) * K_3"""
        p_gem = 1 + self.K_3 * (self.K_1 / (self.K_A * (self.F_t / self.b)) + self.K_2)
        return p_gem

    def E21_74A_LoadConcentrationFactors(self):
        """K_HBeta = 1 + 10 * F_betaY / (F_m / b)"""
        p_gem = 1 + 10 * self.F_betaY / (self.F_m / self.b)
        return p_gem

    def E21_74B_LoadConcentrationFactors(self):
        """ K_HBeta = 2 * sqrt(10 * F_betaY / (F_m / b)"""
        p_gem = 2 * sp.sqrt(10 * self.F_betaY / (self.F_m / self.b))
        return p_gem

    def E21_74C_LoadConcentrationFactors(self):
        """ K_VBeta = K_HBeta ** N_F"""
        p_gem = self.K_HBeta ** self.N_f
        return p_gem

    def E21_75_FlankLineDeviationDueToDeformation(self):
        """ 0.023 * (F_m / b) * [|0.7 + k__1 * (l *s / d_1 ** 2) * ( d_1 / d_as)**4| + 0.3] (b / d_1)**2"""
        p_gem = 0.023 * (self.F_m / self.b) * (abs(0.7 + self.K__1 * (self.l * self.s / self.d_1**2) * (self.d_1 / self.d_as)**4) + 0.3) * (self.b / self.d_1)**2
        return p_gem

    def E21_76A_ManufacturingDependantFlankDeviation(self):
        """ f_ma = c * f_HBeta"""
        p_gem = self.c * self._f_HBeta
        return p_gem

    def E21_76B_ManufacturingDependantFlankDeviation(self):
        """ f_ma = c * 4.16 * b**0.14 * q_H"""
        p_gem = self.c * 4.16 * self.b**0.14 * self.q_H
        return p_gem

    def E21_77_EffectiveDeviationFromFlank(self):
        """ F_betaX = f_ma + 1.33 * f_as"""
        p_gem = self.f_ma + 1.33 * self.f_as
        return p_gem

    def E21_78_EffectiveFlankLineDeviation(self):
        """ F_betaY = F_betaX - y_beta"""
        p_gem = self.F_betaX - self.y_beta
        return p_gem

    def E21_79_ExponentForFactorOfToothBase(self):
        """ N_v = (b/h)**2 / [1 + b/h + (b/h)**2]"""
        p_gem = (self.b / self.h)**2 / (1 + self.b / self.h + (self.b / self.h)**2)
        return p_gem

    def E21_80A_PerimeterFactor(self):
        """ K_HAlpha = epsilon_gama/2 * (0.9+(0.4*c_gama*(f_pe-y_alpha)/(F_tH/b))"""
        p_gem = self.epsilon_gama / 2 * (0.9 + (0.4 * self.c_gama * (self.f_pe - self.y_alpha)/(self.F_tH / self.b)))
        return p_gem

    def E21_80B_PerimeterFactor(self):
        """ K_HAlpha = 0.9 + 0.4 * sqrt(2*(epsilon_gama-1)/epsilon_gama) * (c_gama*(f_pe - y_alpha)/(F_tH / b))"""
        p_gem = 0.9 + 0.4 * sp.sqrt(2*(self.epsilon_gama - 1)/self.epsilon_gama) * (self.c_gama * (self.f_pe - self.y_alpha) / (self.F_tH / self.b))
        return p_gem

    def E21_81A_LoadInfluenceForToothBaseStrength(self):
        """ K_VTot = K_A * K_V * K_Vx * K_Vbeta"""
        p_gem = self.K_A * self.K_V * self.K_VX * self.K_VBeta
        return p_gem

    def E21_81B_LoadInfluenceForContactStrength(self):
        """ K_HTot = K_A * K_V K_HAlpha * K_HBeta"""
        p_gem = self.K_A * self.K_V * self.K_HAlpha * self.K_HBeta
        return  p_gem

    def E21_82_ApproxElocalToothStrength(self):
        """ sigma_V0 = F_t / (b * m_n) * Y_Va * Y_Ka * Y_epsilon * Y_beta"""
        p_gem = self.F_t / (self.b * self.m_n) * self.Y_Va * self.Y_Ka * self.Y_epsilon * self.Y_beta
        return p_gem

    def E21_83_ToothBaseStress(self):
        """ sigma_V1,2 = sigma_V01,2 * K_VTot"""
        p_gem = self.sigma_V012 * self.K_VTot
        return p_gem

    def E21_84A_PermissibleToothBaseStress(self):
        """ sigma_VG = sigma_VLim * Y_ST * Y_NT * Y_delatrelT * Y_RRelT * Y_X"""
        p_gem = self.sigma_VLim * self.Y_ST * self.Y_NT * self.Y_deltaRelT * self.Y_RRelT * self.Y_X
        return p_gem

    def E21_84B_PermissibleToothBaseStress(self):
        """ sigma_VG = 2 * sigma_VLim * Y_NT * Y_X"""
        p_gem = 2 * self.sigma_VLim * self.Y_NT * self.Y_X
        return p_gem

    def E21_85_SafetyOfToothBaseStrength(self):
        """ S_V1,2 = sigma_VG1,2 / sigma_V1,2"""
        p_gem = self.sigma_VG12 / self.sigma_V12
        return p_gem

    def E21_86A_MaximumStress(self):
        """ sigma_HMax = sqrt(F * E / (2 * pi * (1- nu)**2 * b * rho)"""
        p_gem = sp.sqrt(self.F * self.E / (2 * sp.pi * (1 - self.nu**2) * self.b * self.rho))
        return p_gem

    def E21_86B_MaximumStress(self):
        """ sigma_HMax  sqrt(0.175 * F * E / (b * rho))"""
        p_gem = sp.sqrt(0.175 * self.F * self.E / (self.b * self.rho))
        return  p_gem

    def E21_87A_StressInPoleC(self):
        """ sigma_HC = sqrt(0.175 * F_t * E * (u+1) * 2 / (b * d_1 * u * cos**2(alpha) * tan(alpha_r)))"""
        p_gem = sp.sqrt(0.175 * self.F_t * self.E * (self.u + 1) * 2 / (self.b * self.d_1 * self.u * sp.cos(self.alpha)**2 * sp.tan(self.alpha_r)))
        return p_gem

    def E21_87B_StressInPoleC(self):
        """ sigma_HC = sqrt(F_t * (u + 1) / ( b * d_1 * u)) * Z_H * Z_E"""
        p_gem = sp.sqrt(self.F_t * (self.u + 1) / (self.b * self.d_1 * self.u)) * self.Z_E * self.Z_H
        return p_gem

    def E21_88A_FlankStressInPoleC(self):
        """ sigma_H0 = sigma_HC * Z_epsilon * Z_beta """
        p_gem = self.sigma_HC * self.Z_epsilon * self.Z_beta
        return p_gem

    def E21_88B_FlankStressInPoleC(self):
        """ sigma_H0 = Z_H * Z_E * Z_epsilon * Z_beta * sqrt(F_t * (u+1) / (b * d_1 * u)"""
        p_gem = self.Z_H * self.Z_E * self.Z_epsilon * self.Z_beta * sp.sqrt(self.F_t * (self.u + 1) / (self.b * self.d_1 * self.u))
        return p_gem

    def E21_89_ContactStressOnRollCircle(self):
        """ Sigma_H = sigma_H0 * K_HTot"""
        p_gem = self.sigma_H0 * self.K_HTot
        return p_gem

    def E21_90A_AllowableStressFlank(self):
        """ sigma_HG = sigma_HLim * Z_L * Z_vir * Z_R * Z_M * Z_X"""
        p_gem = self.sigma_HLim * self.Z_L * self.Z_vir * self.Z_R * self.Z_M * self.Z_X
        return p_gem

    def E21_90B_SafetyFlankStrength(self):
        """ S_H1,2 = sigma_HG1,2 / sigma_H"""
        p_gem = self.sigma_HG12 / self.sigma_H
        return p_gem








