# -*- coding: utf-8 -*-
"""
This folder will contain - for student's reference - expressions from Roloff & Matek. 
These expressions are only for internal use and e.g. for studying/answering the exam. 
These expressions may never and under no exception be distributed or shared to anyone else 
and serve only for the purpose of students that follow the KULeuven courses on dimensioning of machine parts 
By using these files you commit to adhering to this condition ! 
"""

import sympy as sp
from IPython.display import display


class ShaftConnection:
    
    #create list of symbols to be used in formula's
    (_p_gem, _F_t , _K_lambda , _h , _hprime , _l , _lprime , _b , _n , _phi , _d , _T_eq , _T_nom , _K_A, _K_t \
     , _F_tNom , _F_tMax , _T , _T_max , _R_e , _S_V , _R_m , _S_B , _p_toel , _f_S , _f_H \
     , _d_gem , _e_r, _e_1 , _d_r , _d_1 , _d_2 , _r , _s , _c , _sigma_toel , _L, _D, _d_3 , _d_a1 , _d_a2, _m\
     ,_Q_U , _D_F , _D_Uu , _Q_I , _D_Ii , _sigma_tUi , _sigma_rUi , _sigma_tIi , _sigma_tIu , _sigma_rIu , _p_F \
     , _sigma_vUi , _sigma_vIi, _sigma_vUiLim , _sigma_vIiLim , _R_eU , _R_eI , _S_pU , _S_pI  \
     , _F_S , _S_S , _F_l , _F_res , _p_Fmin , _A_F , _mu , _E_U , _E_I , _nu_U , _nu_I , _Z, _Z_min , _K, _epsilon_Ui , _epsilon_Iu \
     , _G , _Rz_UI , _Rz_Iu , _S_nmin , _S_nmax, _Sprime_nmax , _p_Fmax , _Z_max , _P_T \
     , _T_B , _T_A , _F_i , _pprime_Fmax , _mu_i , _T_U , _T_I, _T_room  , _S_m , _alpha_U , _alpha_I  \
     , _n_g , _pprime_Fmin , _rho_U , _T_n , _N  \
     , _C , _alpha , _D_1 , _D_2 , _a_min , _a_max , _D_Fgem , _S_s , _rho_i   \
     , _T_Tab , _T_tot , _T_res , _F_a , _F_aTab , _F_atot , _f_n , _p_N , _p_A , _C_A \
     , _l_F , _F_N , _F_Kl , _l_1 , _l_2 , _F_VM ) =  \
    sp.symbols('p_gem ,F_t ,K_lambda ,h ,hprime ,l ,lprime ,b ,n ,phi ,d ,T_eq ,T_nom ,K_A ,K_t '\
               + 'F_tNom ,F_tMax ,T ,T_max ,R_e ,S_V ,R_m ,S_B ,p_toel ,f_S ,f_H '\
               +',d_gem ,e_r, e_1 ,d_r ,d_1 ,d_2 ,r ,s ,c ,sigma_toel ,L ,D ,d_3 ,d_a1 ,d_a2, m  '\
               +',Q_U ,D_F ,D_Uu ,Q_I ,D_Ii ,sigma_tUi ,sigma_rUi ,sigma_tIi ,sigma_tIu ,sigma_rIu ,p_F '\
               +',sigma_vUi ,sigma_vIi ,sigma_vUiLim ,sigma_vIiLim ,R_eU ,R_eI ,S_pU ,S_pI '\
               +',F_S ,S_S ,F_l ,F_res ,p_Fmin ,A_F ,mu ,E_U ,E_I ,nu_U ,nu_I ,Z, Z_min ,K ,epsilon_Ui ,epsilon_Iu '\
               +',G ,Rz_UI ,Rz_Iu ,S_nmin ,S_nmax, Sprime_nmax ,p_Fmax ,Z_max ,P_T '\
               +',T_B ,T_A ,F_i ,pprime_Fmax ,mu_i ,T_U , T_I, T_room ,S_m ,alpha_U ,alpha_I '\
               +',n_g ,pprime_Fmin ,rho_U ,T_n ,N '\
               +',C ,alpha ,D_1 ,D_2 ,a_min ,a_max ,D_Fgem ,S_s ,rho_i '  \
               +',T_Tab ,T_tot ,T_res ,F_a ,F_aTab ,F_atot ,f_n ,p_N ,p_A ,C_A ' \
               +',l_F ,F_N ,F_Kl ,l_1 ,l_2 ,F_VM ' )
    
    #create dictionary of symbols to be used by help function
    listOfSymbols = {\
      _p_gem:     'p_gem       # [N/mm²] average pressure'\
      ,_F_t:      'F_t         # [N] tangential load'\
      ,_K_lambda: 'K_lambda    # [] load distribution factor method C: K_lambda = 1;  method B: {tabel 12-2c}'\
      ,_h:        'h           # [mm] height of the key {tabel 12-2a}'\
      ,_hprime:   "hprime      # [mm] h' is the effective height "\
      ,_l:        'l           # [mm] length of the key / length of the press fit /length of cone'\
      ,_lprime:   'lprime      # [mm] effective length of the key'\
      ,_b:        'b           # [mm] curvature width {tabel 12-2a}'\
      ,_n:        'n           # [] number of keys or number of teeth of a spline'\
      ,_phi:      'phi         # [] correction factor based on number of keys'\
      ,_d:        'd           # [mm] diameter of the shaft, for splines: {tabel 12-3a} or addition for weakend section due to press fit screws (multiple ring press fit)'\
      ,_T_eq:     'T_eq        # [Nm] equivalent transmitted torque'\
      ,_T_nom:    'T_nom       # [Nm] nominal transmitted torque'\
      ,_K_A:      'K_A         # [] load factor {tabel 3-5}'\
      ,_K_t:      'K_t         # [] technology factor {equation 3-7; tabel 3-11}'
      ,_F_tNom:   'F_tNom      # [N] nominal tangential force'\
      ,_F_tMax:   'F_tMax      # [N] maximum tangential force'\
      ,_T:        'T           # [Nm] Torque'\
      ,_T_max:    'T_max       # [Nm] maximum static torque to be transmitted'\
      ,_R_e:      'R_e         # [N/mm²] yield strength {tabel 1-1}'\
      ,_S_V:      'S_V         # [] safety factor'\
      ,_R_m:      'R_m         # [N/mm²] tensile strength {tabel 1-1 of 1-2}'\
      ,_S_B:      'S_B         # []'\
      ,_p_toel:   'p_toel      # [N/mm²] permissible pressure'\
      ,_f_S:      'f_S         # [] support factor {tabel 12-2d}'\
      ,_f_H:      'f_H         # [] hardness factor {tabel 12-2d}'\
      ,_d_gem:    'd_gem       # [mm] average profile diameter, (D+d)/2 {tabel 12-3a}'\
      ,_D:        'D           # [mm] largest profile diameter, {tabel 12-3a}'\
      ,_e_r:      'e_r         # [mm] arithmetic eccentricity (d_1 -d_2)/4 {eq 12..3}'\
      ,_e_1:      'e_1         # [mm] eccentricity of polygon {tabel 12-5}'\
      ,_d_r:      'd_r         # [mm] arithmetic theoretical diameter (d_2 + 2e_r) {eq 12.3}'\
      ,_d_1:      'd_1         # [mm] dimension according {tabel 12-5, tabel 12-4}'\
      ,_d_2:      'd_2         # [mm] dimension according {tabel 12-5}'\
      ,_r:        'r           # [mm] dimension according {tabel 12-5}'\
      ,_s:        's           # [mm] minimum shaft wall thickness'\
      ,_c:        'c           # [] profile factor'\
      ,_sigma_toel:'sigma_toel # [N/mm²] to be calculated, helper eq 12.4'\
      ,_L:        'L           # [mm] shaft length'\
      ,_d_3:      'd_3         # [mm] diamter 3, {tabel 12-4b}'\
      ,_d_a1:     'd_a1        # [mm] diamter a1, {tabel 12-4a}'\
      ,_d_a2:     'd_a2        # [mm] diamter a2, {tabel 12-4a}'\
      ,_m:        'm           # [] modulus, {tabel 12-4b}'\
      ,_Q_U:      'Q_U         # [] diamter ratio outer component'\
      ,_D_F:      'D_F         # [mm] diamter: shared diamter or inner diameter Press Ring'\
      ,_D_Uu:     'D_Uu        # [mm] outer diamter outer component'\
      ,_Q_I:      'Q_I         # [] dimater ratio inner component'\
      ,_D_Ii:     'D_Ii        # [mm] inner diamter inner component'\
      ,_sigma_tUi:'sigma_tUi   # [N/mm²] tengential tension outer edge outer component'\
      ,_sigma_rUi:'sigma_rUi   # [N/mm²] radial tension inner edge outer component'\
      ,_sigma_tIi:'sigma_tIi   # [N/mm²] tengential tension inner edge inner component'\
      ,_sigma_tIu:'sigma_tIu   # [N/mm²] tengential tension outer edge inner component'\
      ,_sigma_rIu:'sigma_rIu   # [N/mm²] radial tension uiter edge inner component'\
      ,_p_F:      'p_F         # [N/mm²] contact pressure'\
      ,_sigma_vUi:'sigma_vUi   # [N/mm²] tension  outer component'\
      ,_sigma_vIi:'sigma_vIi   # [N/mm²] tension  inner component'\
      ,_sigma_vUiLim:'sigma_vUiLim   # [N/mm²] tension limit outer component'\
      ,_sigma_vIiLim:'sigma_vIiLim   # [N/mm²] tension limit inner component'\
      ,_R_eU:     'R_eU        # [N/mm²] strain limit outer component'\
      ,_R_eI:     'R_eI        # [N/mm²] strain limit inner component'\
      ,_S_pU:     'S_pU        # [] safety factor plastic deformation outer component'\
      ,_S_pI:     'S_pI        # [] safety factor plastic deformation inner component'\
      ,_F_S:      'F_S         # [N] resulting "tangential force"'\
      ,_S_S:      'S_S         # [] slip safety factor {eq 12.8} '\
      ,_F_l:      'F_l         # [N] "tangential force", longitudinal component'\
      ,_F_res:    'F_res       # [N] "tangential force", combination of torque and longitudinal load'\
      ,_p_Fmin:   'p_Fmin      # [N/mm²] minimum required contact pressure'\
      ,_A_F:      'A_F         # [mm²] contact area of connection'\
      ,_mu:       'mu          # [] friction coefficient {tabel 12.6a}'\
      ,_E_U:      'E_U         # [N/mm²] elastic modulus outer component'\
      ,_E_I:      'E_I         # [N/mm²] elastic modulus inner component'\
      ,_nu_U:     'nu_U        # [] poisson ratio outer component'\
      ,_nu_I:     'nu_I        # [] possion ratio inner component'\
      ,_Z:        'Z           # [mm] press fit'\
      ,_Z_min:    'Z_min       # [mm] minimum required press fit'\
      ,_K:        'K           # [] helper variable {eq 12.12}'\
      ,_epsilon_Ui:'epsilon_Ui # [] relative strain, outer component, inner side'\
      ,_epsilon_Iu:'epsilon_Iu # [] relative strain, inner component, outer side'\
      ,_G:        'G           # [mm] roughness decrease'\
      ,_Rz_UI:    'Rz_UI       # [µm] roughness outer component, inner side'\
      ,_Rz_Iu:    'Rz_Iu       # [µm] roughness inner component, outer side'\
      ,_S_nmin:   'S_nmin      # [mm] minimum permissible over size'\
      ,_S_nmax:   'S_nmax      # [mm] maximum permissible over size'\
      ,_Sprime_nmax: 'Sprime_nmax # [mm] effectively used maximum oversize'\
      ,_p_Fmax:   'p_Fmax      # [N/mm²] maximum permissible contact pressure'\
      ,_Z_max:    'Z_max       # [mm] maximum permissible press fit'\
      ,_P_T:      'P_T         # [µm] fitting tolerance'\
      ,_T_B:      'T_B         # [µm] tolerance field outer component'\
      ,_T_A:      'T_A         # [µm] tolerance field inner component'\
      ,_F_i:      'F_i         # [N] maximum pressing force'\
      ,_pprime_Fmax:'pprime_Fmax   # [N/mm²] effective maximal contact pressure'\
      ,_mu_i:     'mu_i        # [] friction coeficient for press fitting {tabel 12-6a}'\
      ,_T_U:      'T_U         # [°C] mounting temperature outer component'\
      ,_T_I:      'T_I         # [°C] mounting temperature inner component'\
      ,_T_room:   'T_room      # [°C] room temperature'\
      ,_S_m:      'S_m         # [mm] minimum required assembling clearance'\
      ,_alpha_U:  'alpha_U     # [1/K] outer component expansion coefficient {tabel 12-6}'\
      ,_alpha_I:  'alpha_I     # [1/K] inner component expansion coefficient {tabel 12-6}'\
      ,_n_g:      'n_g         # [rpm] critical speed at which the minimum required pressure is reached'\
      ,_pprime_Fmin:'pprime_Fmin   # [N/mm²] effective minimum pressure @ N=0 rpm'\
      ,_rho_U:    'rho_U       # [kg/m³] outer component denisity'\
      ,_T_n:      'T_n         # [Nm] transmissable torque as function of rotational speed'\
      ,_N:        'N           # [rpm] rotationl speed of shaft'\
      ,_C:        'C           # [] cone shape ratio or form factor {eq 12.36}'
      ,_alpha:    'alpha       # [°] angle of conical press fit'\
      ,_D_1:      'D_1         # [mm] minimum diameter of conical press fit'\
      ,_D_2:      'D_2         # [mm] maximum diameter of conical press fit'\
      ,_a_min:    'a_min       # [mm] minimum displacement distance'\
      ,_a_max:    'a_max       # [mm] maximum displacement distance'\
      ,_D_Fgem:   'D_Fgem      # [mm] average contact diameter'\
      ,_S_s:      'S_s         # [] slip safety factor {1.2<->1.5}'\
      ,_rho_i:    'rho_i       # [°] friction angle press fitting'\
      ,_T_Tab:    'T_Tab       # [Nm] Transmittable torque of a single pressure ring'\
      ,_T_tot:    'T_tot       # [Nm] Transmittable torque of f_n pressure rings'\
      ,_T_res:    'T_res       # [Nm] resulting Torque for pressure rings'    
      ,_F_a:      'F_a         # [N] Axial pressure pressure ring'\
      ,_F_aTab:   'F_aTab      # [N] Axial pressure on a single pressure ring'\
      ,_F_atot:   'F_atot      # [N] Total axial pressure of f_n pressure rings'\
      ,_f_n:      'f_n         # [] numer of pressure rings'\
      ,_p_N:      'p_N         # [N/mm²] local surface pressure on shaft'\
      ,_p_A:      'p_A         # [N/mm²] local surface pressure on hub'\
      ,_C_A:      'C_A         # [] form factor for hollow shafts {0.8<->1.0}'\
      ,_l_F:      'l_F         # [mm] length of clamp connection '\
      ,_F_N:      'F_N         # [N] required clamping force'\
      ,_F_Kl:     'F_Kl        # [N] required clamping force / bolt'\
      ,_l_1:      'l_1         # [mm] length pinching point to center'\
      ,_l_2:      'l_2         # [mm] length pinching point to bolt center'\
      ,_F_VM:     'F_VM        # [N] Tensioning force of bolt'\
          }
                  
        
    def __init__(self):
        
        # on initialisation all values will be set to their symbolic couterpart

        self.p_gem=self._p_gem
        self.F_t=self._F_t
        self.K_lambda=self._K_lambda
        self.h=self._h
        self.hprime=self._hprime
        self.l=self._l
        self.lprime=self._lprime
        self.b=self._b
        self.n=self._n
        self.phi=self._phi
        self.d=self._d
        self.T_eq=self._T_eq
        self.T_nom=self._T_nom
        self.K_A=self._K_A
        self.K_t=self._K_t 
        self.F_tNom=self._F_tNom
        self.F_tMax=self._F_tMax
        self.T=self._T
        self.T_max=self._T_max
        self.R_e=self._R_e
        self.S_V=self._S_V
        self.R_m=self._R_m
        self.S_B=self._S_B
        self.p_toel=self._p_toel
        self.f_S=self._f_S
        self.f_H=self._f_H       
        self.d_gem=self._d_gem
        self.D = self._D
        self.e_r=self._e_r
        self.e_1=self._e_1
        self.d_r=self._d_r
        self.d_1=self._d_1
        self.d_2=self._d_2
        self.r=self._r
        self.s=self._s
        self.c=self._c
        self.sigma_toel=self._sigma_toel
        self.L=self._L  
        self.d_3=self._d_3
        self.d_a1=self._d_a1
        self.d_a2=self._d_a2
        self.m=self._m
        self.Q_U=self._Q_U
        self.D_F=self._D_F
        self.D_Uu=self._D_Uu
        self.Q_I=self._Q_I
        self.D_Ii=self._D_Ii
        self.sigma_tUi=self._sigma_tUi
        self.sigma_rUi=self._sigma_rUi
        self.sigma_tIi=self._sigma_tIi
        self.sigma_tIu=self._sigma_tIu
        self.sigma_rIu=self._sigma_rIu
        self.p_F=self._p_F
        self.sigma_vUi=self._sigma_vUi
        self.sigma_vIi=self._sigma_vIi
        self.sigma_vUiLim=self._sigma_vUiLim
        self.sigma_vIiLim=self._sigma_vIiLim        
        self.R_eU=self._R_eU
        self.R_eI=self._R_eI
        self.S_pU=self._S_pU
        self.S_pI=self._S_pI
        self.F_S=self._F_S
        self.S_S=self._S_S
        self.F_l=self._F_l
        self.F_res=self._F_res
        self.p_Fmin=self._p_Fmin
        self.A_F=self._A_F
        self.mu=self._mu
        self.E_U=self._E_U
        self.E_I=self._E_I
        self.nu_U=self._nu_U
        self.nu_I=self._nu_I
        self.Z=self._Z
        self.Z_min=self._Z_min
        self.K=self._K
        self.epsilon_Ui=self._epsilon_Ui
        self.epsilon_Iu=self._epsilon_Iu      
        self.G=self._G
        self.Rz_UI=self._Rz_UI
        self.Rz_Iu=self._Rz_Iu
        self.S_nmin=self._S_nmin
        self.S_nmax=self._S_nmax
        self.Sprime_nmax=self._Sprime_nmax
        self.p_Fmax=self._p_Fmax
        self.Z_max=self._Z_max
        self.P_T=self._P_T        
        self.T_B=self._T_B
        self.T_A=self._T_A
        self.F_i=self._F_i
        self.pprime_Fmax=self._pprime_Fmax
        self.mu_i=self._mu_i
        self.T_U=self._T_U
        self.T_I=self._T_I
        self.T_room=self._T_room
        self.S_m=self._S_m
        self.alpha_U=self._alpha_U
        self.alpha_I=self._alpha_I     
        self.n_g=self._n_g
        self.pprime_Fmin=self._pprime_Fmin
        self.rho_U=self._rho_U
        self.T_n=self._T_n
        self.N=self._N             
        self.C=self._C
        self.alpha=self._alpha
        self.D_1=self._D_1
        self.D_2=self._D_2
        self.a_min=self._a_min
        self.a_max=self._a_max
        self.D_Fgem=self._D_Fgem
        self.S_s=self._S_s
        self.rho_i=self._rho_i
        self.T_Tab=self._T_Tab
        self.T_tot=self._T_tot
        self.T_res=self._T_res
        self.F_a=self._F_a
        self.F_aTab=self._F_aTab
        self.F_atot=self._F_atot
        self.f_n=self._f_n
        self.p_N=self._p_N
        self.p_A=self._p_A
        self.C_A=self._C_A                
        self.l_F=self._l_F
        self.F_N=self._F_N
        self.F_Kl=self._F_Kl
        self.l_1=self._l_1
        self.l_2=self._l_2
        self.F_VM=self._F_VM        
                                  
    def CalcValue(self, MyExpression, p_gem=None ,F_t=None ,K_lambda=None ,h=None ,hprime=None ,l=None ,lprime=None \
                  ,b=None ,n=None ,phi=None ,d=None ,T_eq=None ,T_nom=None ,K_A=None, K_t=None \
                  ,F_tNom=None ,F_tMax=None ,T=None ,T_max=None ,R_e=None \
                  ,S_V=None ,R_m=None ,S_B=None ,p_toel=None ,f_S=None ,f_H=None\
                  ,d_gem=None, D=None ,e_r=None, e_1=None ,d_r=None ,d_1=None ,d_2=None ,r=None ,s=None ,c=None ,sigma_toel=None ,L=None\
                  ,d_3=None ,d_a1=None ,d_a2=None, m=None  \
                  ,Q_U=None ,D_F=None ,D_Uu=None ,Q_I=None ,D_Ii=None ,sigma_tUi=None ,sigma_rUi=None ,sigma_tIi=None ,sigma_tIu=None \
                  ,sigma_rIu=None ,p_F=None ,sigma_vUi=None ,sigma_vIi=None \
                  ,sigma_vUiLim=None ,sigma_vIiLim=None ,R_eU=None ,R_eI=None ,S_pU=None ,S_pI=None\
                  ,F_S=None ,S_S=None ,F_l=None ,F_res=None ,p_Fmin=None ,A_F=None ,mu=None ,E_U=None\
                  ,E_I=None ,nu_U=None ,nu_I=None ,Z=None ,Z_min=None, K=None, epsilon_Ui=None ,epsilon_Iu=None\
                  ,G=None ,Rz_UI=None ,Rz_Iu=None ,S_nmin=None ,S_nmax=None ,Sprime_nmax=None, p_Fmax=None ,Z_max=None ,P_T=None \
                  ,T_B=None ,T_A=None ,F_i=None ,pprime_Fmax=None ,mu_i=None ,T_U=None ,T_I=None ,T_room=None ,S_m=None ,alpha_U=None ,alpha_I=None\
                  ,n_g=None ,pprime_Fmin=None ,rho_U=None ,T_n=None ,N=None\
                  ,C=None ,alpha=None ,D_1=None ,D_2=None ,a_min=None ,a_max=None ,D_Fgem=None ,S_s=None ,rho_i=None  \
                  ,T_Tab=None ,T_tot=None, T_res=None ,F_a=None ,F_aTab=None ,F_atot=None ,f_n=None ,p_N=None ,p_A=None ,C_A=None \
                  ,l_F=None ,F_N=None ,F_Kl=None ,l_1=None ,l_2=None ,F_VM=None ):
        """
        calculate specific values, 
        use this function when evaluating for multiple values
        MyExpression should be the specific expression to evaluate
        """

        values = {\
                  self._p_gem:(p_gem if p_gem is not None else self.p_gem)\
                  ,self._F_t:(F_t if F_t is not None else self.F_t)\
                  ,self._K_lambda:(K_lambda if K_lambda is not None else self.K_lambda)\
                  ,self._h:(h if h is not None else self.h)\
                  ,self._hprime:(hprime if hprime is not None else self.hprime)\
                  ,self._l:(l if l is not None else self.l)\
                  ,self._lprime:(lprime if lprime is not None else self.lprime)\
                  ,self._b:(b if b is not None else self.b)\
                  ,self._n:(n if n is not None else self.n)\
                  ,self._phi:(phi if phi is not None else self.phi)\
                  ,self._d:(d if d is not None else self.d)\
                  ,self._T_eq:(T_eq if T_eq is not None else self.T_eq)\
                  ,self._T_nom:(T_nom if T_nom is not None else self.T_nom)
                  ,self._K_A:(K_A if K_A is not None else self.K_A)\
                  ,self._K_t:(K_t if K_t is not None else self.K_t)  
                  ,self._F_tNom:(F_tNom if F_tNom is not None else self.F_tNom)\
                  ,self._F_tMax:(F_tMax if F_tMax is not None else self.F_tMax)\
                  ,self._T:(T if T is not None else self.T)\
                  ,self._T_max:(T_max if T_max is not None else self.T_max)\
                  ,self._R_e:(R_e if R_e is not None else self.R_e)\
                  ,self._S_V:(S_V if S_V is not None else self.S_V)\
                  ,self._R_m:(R_m if R_m is not None else self.R_m)\
                  ,self._S_B:(S_B if S_B is not None else self.S_B)\
                  ,self._p_toel:(p_toel if p_toel is not None else self.p_toel)\
                  ,self._f_S:(f_S if f_S is not None else self.f_S)\
                  ,self._f_H:(f_H if f_H is not None else self.f_H)\
                  ,self._d_gem:(d_gem if d_gem is not None else self.d_gem)\
                  ,self._D:(D if D is not None else self.D)\
                  ,self._e_r:(e_r if e_r is not None else self.e_r)\
                  ,self._e_1:(e_1 if e_1 is not None else self.e_1)\
                  ,self._d_r:(d_r if d_r is not None else self.d_r)\
                  ,self._d_1:(d_1 if d_1 is not None else self.d_1)\
                  ,self._d_2:(d_2 if d_2 is not None else self.d_2)\
                  ,self._r:(r if r is not None else self.r)\
                  ,self._s:(s if s is not None else self.s)\
                  ,self._c:(c if c is not None else self.c)\
                  ,self._sigma_toel:(sigma_toel if sigma_toel is not None else self.sigma_toel)\
                  ,self._L:(L if L is not None else self.L)\
                  ,self._d_3:(d_3 if d_3 is not None else self.d_3)\
                  ,self._d_a1:(d_a1 if d_a1 is not None else self.d_a1)\
                  ,self._d_a2:(d_a2 if d_a2 is not None else self.d_a2)\
                  ,self._m:(m if m is not None else self.m)\
                  ,self._Q_U:(Q_U if Q_U is not None else self.Q_U)\
                  ,self._D_F:(D_F if D_F is not None else self.D_F)\
                  ,self._D_Uu:(D_Uu if D_Uu is not None else self.D_Uu)\
                  ,self._Q_I:(Q_I if Q_I is not None else self.Q_I)\
                  ,self._D_Ii:(D_Ii if D_Ii is not None else self.D_Ii)\
                  ,self._sigma_tUi:(sigma_tUi if sigma_tUi is not None else self.sigma_tUi)\
                  ,self._sigma_rUi:(sigma_rUi if sigma_rUi is not None else self.sigma_rUi)\
                  ,self._sigma_tIi:(sigma_tIi if sigma_tIi is not None else self.sigma_tIi)\
                  ,self._sigma_tIu:(sigma_tIu if sigma_tIu is not None else self.sigma_tIu)\
                  ,self._sigma_rIu:(sigma_rIu if sigma_rIu is not None else self.sigma_rIu)\
                  ,self._p_F:(p_F if p_F is not None else self.p_F)\
                  ,self._sigma_vUi:(sigma_vUi if sigma_vUi is not None else self.sigma_vUi)\
                  ,self._sigma_vIi:(sigma_vIi if sigma_vIi is not None else self.sigma_vIi)\
                  ,self._sigma_vUiLim:(sigma_vUiLim if sigma_vUiLim is not None else self.sigma_vUiLim)\
                  ,self._sigma_vIiLim:(sigma_vIiLim if sigma_vIiLim is not None else self.sigma_vIiLim)\
                  ,self._R_eU:(R_eU if R_eU is not None else self.R_eU)\
                  ,self._R_eI:(R_eI if R_eI is not None else self.R_eI)\
                  ,self._S_pU:(S_pU if S_pU is not None else self.S_pU)\
                  ,self._S_pI:(S_pI if S_pI is not None else self.S_pI)\
                  ,self._F_S:(F_S if F_S is not None else self.F_S)\
                  ,self._S_S:(S_S if S_S is not None else self.S_S)\
                  ,self._F_l:(F_l if F_l is not None else self.F_l)\
                  ,self._F_res:(F_res if F_res is not None else self.F_res)\
                  ,self._p_Fmin:(p_Fmin if p_Fmin is not None else self.p_Fmin)\
                  ,self._A_F:(A_F if A_F is not None else self.A_F)\
                  ,self._mu:(mu if mu is not None else self.mu)\
                  ,self._E_U:(E_U if E_U is not None else self.E_U)\
                  ,self._E_I:(E_I if E_I is not None else self.E_I)\
                  ,self._nu_U:(nu_U if nu_U is not None else self.nu_U)\
                  ,self._nu_I:(nu_I if nu_I is not None else self.nu_I)\
                  ,self._Z:(Z if Z is not None else self.Z)\
                  ,self._Z_min:(Z_min if Z_min is not None else self.Z_min)\
                  ,self._K:(K if K is not None else self.K)\
                  ,self._epsilon_Ui:(epsilon_Ui if epsilon_Ui is not None else self.epsilon_Ui)\
                  ,self._epsilon_Iu:(epsilon_Iu if epsilon_Iu is not None else self.epsilon_Iu)\
                  ,self._G:(G if G is not None else self.G)\
                  ,self._Rz_UI:(Rz_UI if Rz_UI is not None else self.Rz_UI)\
                  ,self._Rz_Iu:(Rz_Iu if Rz_Iu is not None else self.Rz_Iu)\
                  ,self._S_nmin:(S_nmin if S_nmin is not None else self.S_nmin)\
                  ,self._S_nmax:(S_nmax if S_nmax is not None else self.S_nmax)\
                  ,self._Sprime_nmax:(Sprime_nmax if Sprime_nmax is not None else self.Sprime_nmax)\
                  ,self._p_Fmax:(p_Fmax if p_Fmax is not None else self.p_Fmax)\
                  ,self._Z_max:(Z_max if Z_max is not None else self.Z_max)\
                  ,self._P_T:(P_T if P_T is not None else self.P_T)\
                  ,self._T_B:(T_B if T_B is not None else self.T_B)\
                  ,self._T_A:(T_A if T_A is not None else self.T_A)\
                  ,self._F_i:(F_i if F_i is not None else self.F_i)\
                  ,self._pprime_Fmax:(pprime_Fmax if pprime_Fmax is not None else self.pprime_Fmax)\
                  ,self._mu_i:(mu_i if mu_i is not None else self.mu_i)\
                  ,self._T_U:(T_U if T_U is not None else self.T_U)\
                  ,self._T_I:(T_I if T_I is not None else self.T_I)\
                  ,self._T_room:(T_room if T_room is not None else self.T_room)\
                  ,self._S_m:(S_m if S_m is not None else self.S_m)\
                  ,self._alpha_U:(alpha_U if alpha_U is not None else self.alpha_U)\
                  ,self._alpha_I:(alpha_I if alpha_I is not None else self.alpha_I)\
                  ,self._n_g:(n_g if n_g is not None else self.n_g)\
                  ,self._pprime_Fmin:(pprime_Fmin if pprime_Fmin is not None else self.pprime_Fmin)\
                  ,self._rho_U:(rho_U if rho_U is not None else self.rho_U)\
                  ,self._T_n:(T_n if T_n is not None else self.T_n)\
                  ,self._N:(N if N is not None else self.N)\
                  ,self._C:(C if C is not None else self.C)\
                  ,self._alpha:(alpha if alpha is not None else self.alpha)\
                  ,self._D_1:(D_1 if D_1 is not None else self.D_1)\
                  ,self._D_2:(D_2 if D_2 is not None else self.D_2)\
                  ,self._a_min:(a_min if a_min is not None else self.a_min)\
                  ,self._a_max:(a_max if a_max is not None else self.a_max)\
                  ,self._D_Fgem:(D_Fgem if D_Fgem is not None else self.D_Fgem)\
                  ,self._S_s:(S_s if S_s is not None else self.S_s)\
                  ,self._rho_i:(rho_i if rho_i is not None else self.rho_i)\
                  ,self._T_Tab:(T_Tab if T_Tab is not None else self.T_Tab)\
                  ,self._T_tot:(T_tot if T_tot is not None else self.T_tot)\
                  ,self._T_res:(T_res if T_res is not None else self.T_res)\
                  ,self._F_a:(F_a if F_a is not None else self.F_a)\
                  ,self._F_aTab:(F_aTab if F_aTab is not None else self.F_aTab)\
                  ,self._F_atot:(F_atot if F_atot is not None else self.F_atot)\
                  ,self._f_n:(f_n if f_n is not None else self.f_n)\
                  ,self._p_N:(p_N if p_N is not None else self.p_N)\
                  ,self._p_A:(p_A if p_A is not None else self.p_A)\
                  ,self._C_A:(C_A if C_A is not None else self.C_A)\
                  ,self._l_F:(l_F if l_F is not None else self.l_F)\
                  ,self._F_N:(F_N if F_N is not None else self.F_N)\
                  ,self._F_Kl:(F_Kl if F_Kl is not None else self.F_Kl)\
                  ,self._l_1:(l_1 if l_1 is not None else self.l_1)\
                  ,self._l_2:(l_2 if l_2 is not None else self.l_2)\
                  ,self._F_VM:(F_VM if F_VM is not None else self.F_VM)\
                      }
        
        r = MyExpression.evalf(subs = values)
        return(r)

    
    def ReOrderEquation(self, Lhand, ExpIn, Var2Ext):
        """
        Lhand: a text with the sympbol on the left hand side, written as a text e.g. 'F_t'
        ExpIn: the symbolic expression for the value on the left had side
        Var2Ext: a text with the name of the symbol to be extracted
        """
        # from the expression, create an equation
        Eq2Use = sp.Eq(sp.symbols(Lhand),ExpIn)
        # solve the equation for a given symbol
        Exp_result = sp.solve(Eq2Use,sp.symbols(Var2Ext))
        if len(Exp_result) != 1:
            raise Warning("!!! multiple symbolic solutions found !!! " + str(len(Exp_result)) + " answers found")
        else: 
            return Exp_result[0] 
        
    def MyHelp(self,Expression):
        display(Expression)
        for tt in Expression.free_symbols: print(self.listOfSymbols[tt])
                               
    def E12_1A_KeyAveragePressure(self):
        """ p_gem = F_t * K_Lambda / (hprime * lprime * n * phi) """
        p_gem = self.F_t * self.K_lambda / (self.hprime * self.lprime * self.n * self.phi)
        return p_gem
    
    def E12_1B_KeyAveragePressure(self):
        """ p_gem = 2 * T_eq  * K_Lambda / (d * hprime * lprime * n * phi) """
        p_gem = 2 * self.T_eq  * self.K_lambda / (self.d * self.hprime * self.lprime * self.n * self.phi)
        return p_gem
    
    def E12_1_hA_DynamicForce(self):
        """ F_t = K_A * F_tNom """
        F_t = self.K_A * self.F_tNom
        return F_t
    
    def E12_1_hB_StaticForce(self):
        """ F_t = F_tMax """
        F_t = self.F_tMax
        return F_t
    
    def E12_1_hC_DynamicLoadTorque(self):
        """ T_eq = K_A * T_nom """
        T_eq = self.K_A * self.T_nom
        return T_eq
    
    def E12_1_hD_StaticLoadTorque(self):
        """ T_eq = T_max """
        T_eq =  self.T_max
        return T_eq
    
    def E12_1_hE_PermissiblePressure(self):
        """ p_toel = R_e / S_V """
        p_toel = self.R_e / self.S_V
        return p_toel
    
    def E12_1_hF_PermissiblePressure(self):
        """ p_toel = R_m / S_B """
        p_toel = self.R_m / self.S_B
        return p_toel

    def E12_1_hG_PermissiblePressure(self):
        """ p_toel = f_S * f_H * R_e / S_V """
        p_toel = self.f_S * self.f_H * self.R_e / self.S_V
        return p_toel

    def E12_1_hH_PermissiblePressure(self):
        """ p_toel = f_S * R_m / S_B """
        p_toel = self.f_S * self.R_e / self.S_V
        return p_toel       
    
    def E12_1_hI_KeyEffectiveLength(self):
        """ lprime = l - b """
        lprime = self.l - self.b
        return lprime
    
    def E12_1_hJ_KeyEffectiveHeight(self):
        """ hprime = 0.45 * h """
        hprime = 0.45 * self.h
        return hprime    
    
    def E12_2_SplineAveragePressure(self):
        """ p_gem = 2 * T *1E3 / (d_gem * L * hprime * 0.75 * n) """
        p_gem = 2 * self.T*1E3  / (self.d_gem * self.L * self._hprime * 0.75 * self.n)
        return p_gem
    
    def E12_2_hA_d_gem(self):
        """ d_gem = (D +d)/2 """
        d_gem = (self.D + self.d) / 2
        return d_gem
    
    def E12_2_hB_h_1(self):
        """ hprime = 0.4 * (D -d) """
        hprime = 0.4 * (self.D - self.d)
        return hprime
    
    def E12_2_hC_h_1_DIN5480(self):
        """ hprime = 0.5 * (d_a1 -(d_a2 +0.16*m))"""
        hprime = 0.5 * (self.d_a1 -(self.d_a2 +0.16*self.m))
        return hprime
    
    def E12_2_hD_h_1_DIN5481(self):
        """ hprime = 0.5*(d_3-d_1) """
        hprime = 0.5*(self.d_3-self.d_1)
        return hprime
    
    def E12_3A_PolygonAveragePressure(self):
        """ p_gem = T *1E3 / (lprime*(0.75*pi*e_1*d_1+0.05*d_1**2)) """
        p_gem = self.T*1E3 / (self.lprime * (0.75 -sp.pi * self.e_1 * self.d_1 + 0.05*self.d_1**2))
        return p_gem
    
    def E12_3B_PolygonAveragePressure(self):
        """ p_gem = T*1E3 / (lprime * (pi *e_r *d_r + 0.05*d_r**2)) """
        p_gem = self.T*1E3 / (self._lprime * (sp.pi * self.e_r * self.d_r + 0.05* self.d_r**2))
        return p_gem
    
    def E12_3_hA_T(self):
        """ T_eq = K_A * T_nom """
        T_eq = self.K_A * self.T_nom
        return T_eq
    
    def E12_3_hB_e_r(self):
        """ e_r = (d_1 - d_2) / 4 """
        e_r = (self.d_1 - self.d_2)/4
        return e_r
    
    def E12_3_hC_d_r(self):
        """ d_r = d_2 + 2*e_r """
        d_r = self.d_2 + 2*self.e_r
        return d_r
    
    def E12_4_MinShaftThickness(self):
        """ s = c * sp.sqrt( T*1E3 / (sigma_toel * L)) """
        s = self.c * sp.sqrt(self.T*1E3/(self.sigma_toel*self.L))
        return s
    
    def E12_4_hA_T(self):
        """ T_eq = K_A * T_nom """
        T_eq = self.K_A * self.T_nom
        return T_eq
    
    def E12_4_hB_sigma_toel(self):
        """ sigma_toel = R_e / S_V """
        sigma_toel = self.R_e / self.S_V
        return sigma_toel
    
    def E12_4_hC_sigma_toel(self):
        """ sigma_toel = R_m / S_B """
        sigma_toel = self.R_m / self.S_B
        return sigma_toel
    
    def E12_5_hA_Q_U(self):
        """ Q_U = (D_F/D_Uu) """
        Q_U = self.D_F / self.D_Uu
        return Q_U

    def E12_5_hB_Q_I(self):
        """ Q_I = (D_Ii /D_F) """
        Q_I = self.D_Ii / self.D_F
        return Q_I
    
    def E12_5A_sigma_tUi(self):
        """ sigma_tUi = p_F * (1+Q_U**2)/(1-Q_U**2) """
        sigma_tUi = self.p_F * (1+ self.Q_U**2)/(1 - self.Q_U**2)
        return sigma_tUi
    
    def E12_5B_sigma_tUu(self):
        """ sigma_tUu = p_F * (1+Q_U**2)/(1-Q_U**2) - p_F"""
        sigma_tUu = self.p_F * (1+ self.Q_U**2)/(1 - self.Q_U**2) - self.p_F
        return sigma_tUu
    
    def E12_6_hA_Q_I(self):
        """ Q_I = D_Ii / D_F """
        Q_I = self.D_Ii / self.D_F
        return Q_I

    def E12_6A_sigma_tIi(self):
        """ sigma_tIi = -1 * (p_F * (1+Q_I**2)/(1-Q_I**2) + p_F) """
        sigma_tIi = -1 * (self.p_F * (1+self.Q_I**2)/(self.Q_I) + self.p_F)
        return sigma_tIi
    
    def E12_6B_sigma_tIu(self):
        """ sigma_tIu = -1 * (p_F * (1+Q_I**2)/(1-Q_I**2)) """
        sigma_tIu = -1 * (self.p_F *  (1+self.Q_I**2)/(1-self.Q_I**2))
        return sigma_tIu()
    
    def E12_7A_sigma_vUi(self):
        """ sigma_vUi = 2 * p_F / (1-Q_u**2) 
            the limit is to be set using sigma_vUiLim """
        sigma_vUi = 2* self.p_F / (1- self.Q_U**2)
        return sigma_vUi
    
    def E12_7B_sigma_vUiLim(self):
        """ sigma_vUiLim = 2/sqrt(3) * ReU/SpU """
        sigma_vUiLim = (2/sp.sqrt(3)) * (self.R_eU/self.S_pU)
        return sigma_vUiLim 
    
    def E12_7C_sigma_vIi(self):
        """ sigma_vIi = -1*2*p_F / (1-Q_I**2) 
            the limit is to be set using sigma_vIiLim"""
        sigma_vIi = sp.Abs(-2*self.p_F / (1-self.Q_I**2))
        return sigma_vIi
    
    def E12_7D_sigma_vIiLim(self):
        """ sigma_vIiLim = 2/sqrt(3) * R__eI/S_pI """
        sigma_vIiLim = (2/sp.sqrt(3)) * self.R_eI/self.S_pI
        return sigma_vIiLim
    
    def E12_8_hA_F_res(self):
        """ F_res = sqrt(F_t**2+F_l**2) """
        F_res = sp.sqrt(self.F_t**2 + self.F_l**2)
        return F_res
    
    def E12_8_F_S(self):
        """ F_S = S_S * K_A * F_res """
        F_S = self.S_S * self.K_A * self.F_res 
        return F_S
    
    def E12_9_p_Fmin(self):
        """ p_Fmin =  F_S / (A_F * mu) """
        p_Fmin = self.F_S / (self.A_F * self.mu)
        return p_Fmin

    def E12_9_hA_AF(self):
        """D *  pi * L"""
        A_F = self.D_F * sp.pi *  self.l_F
        return A_F
    
    def E12_10_epsilon_Ui(self):
        """ epsilon_Ui = (p_F / E_U) * ( (1+Q_U**2)/(1-Q_U**2) + nu_U) """
        epsilon_Ui = (self.p_F/self.E_U) * ( (1+self.Q_U**2)/(1-self.Q_U**2) + self.nu_U)
        return epsilon_Ui
    
    def E12_11_epsilon_Iu(self):
        """ epsilon_Iu = (p_F / E_I) *  ( (1+Q_I**2) / (1-Q_I**2) -nu_I ) """
        epsilon_Iu = (self.p_F / self.E_I) * ( (1+self.Q_I**2 ) / (1-self.QI**2) - self.nu_I)
        return epsilon_Iu
    
    def E12_12_K(self):
        """ K = E_U/E_I * ( (1+Q_I**2)/(1-Q_I**2)-nu_I) + (1+Q_U**2)/(1-Q_U**2) + nu_U """
        K = self.E_U/self.E_I * ( (1+self.Q_I**2)/(1-self.Q_I**2) - self.nu_I) + (1+self.Q_U**2)/(1-self.Q_U**2) + self.nu_U
        return K
    
    def E12_12_hA_Z(self):
        """ Z = D_F * (epsilon_Ui + epsilon_Iu) """
        Z = self.D_F * (self.epsilon_Ui + self.epsilon_Iu)
        return Z
        
    def E12_13_Z_min(self):
        """ Z_min = p_Fmin * D_F / E_U * K """
        z_min = self.p_Fmin * self.D_F / self.E_U * self.K
        return z_min
    
    def E12_14_G(self):
        """ G = 0.8*(Rz_Ui+Rz_Iu)*1E-3 """
        G = 0.8 * (self.Rz_UI + self.Rz_Iu)
        return G
    
    def E12_15_S_nmin(self):
        """ S_nmin = Z_min + G
        S_nmin: [mm] """
        S_nmin = self.Z_min + self.G
        return S_nmin
    
    def E12_16A_p_Fmax_Outer(self):
        """ p_Fmax = (ReU/SpU)*(1-Q_u**2/(sqrt(3))) """
        p_Fmax = (self.R_eU/self.S_pU) * ((1-self.Q_U**2)/sp.sqrt(3))
        return p_Fmax
    
    def E12_16B_p_Fmax_InnerHollow(self):
        """ p_Fmax = (ReI/SpI)*(1-Q_I**2/(sqrt(3))) """
        p_Fmax = (self.R_eI/self.S_pI) * ((1-self.Q_I**2)/sp.sqrt(3))
        return p_Fmax
        
    def E12_16B_p_Fmax_InnerMassive(self):
        """ p_Fmax = (ReI/SpI)*(2/(sqrt(3))) """
        p_Fmax = (self.R_eI/self.S_pI) * ((2)/sp.sqrt(3))
        return p_Fmax    
    
    def E12_17_Z_max(self):
        """ Z_max = (p_Fmax * D_F / E_U ) * K """
        Z_max = (self.p_Fmax * self.D_F / self.E_U) * self.K
        return Z_max
    
    def E12_18_Snmax(self):
        """ S_nmax = Z_max + G """
        S_nmax = self.Z_max + self.G
        return S_nmax
    
    def E12_19_P_T(self):
        """ P_T = (S_nmax - S_nmin) *1E3 """
        P_T = (self.S_nmax - self.S_nmin)
        return P_T
    
    def E12_20_P_T(self):
        """ P_T = T_B + T_A """
        P_T = self.T_B + self.T_A
        return P_T

    def E12_20_hA_TB(self):
        """ T_B = 0.6*P_T 
        for groups 1-3 0.6 is adviced"""
        T_B = 0.6  * self.P_T
        return T_B
    
    def E12_21_F_i_PressFittingForce(self):
        """ F_i = A_F * pprime_Fmax * mu_i """
        F_i = self.A_F * self.pprime_Fmax * self.mu_i
        return F_i
        
    def E12_22_T_U_TemperatureOuterPart(self):
        """ T_U = T_room + (Sprime_nmax+Sm)/(alpha_U.D_F) + alpha_I/alpha_U * (T_I - T_room) """
        T_U = self.T_room + (self.Sprime_nmax+self.S_m)/(self.alpha_U*self.D_F) + self.alpha_I/self.alpha_U * (self.T_I -self.T_room)
        return T_U
    
    def E12_23a_n_g_BoundarySpeed(self):
        """ n_g = 60* 2 / (pi *D_Uu) * sqrt(2*pprime_Fmin / (((3 + nu_U)*(1-Q_U**2)*rho))) 
            [n_g] in rpm:  formula 12_23a * 60 seconds
            [rho] in kg/mm³  
            [D_Uu] in mm
        """
        n_g = 60 *1E6 * 2 / (sp.pi *  self.D_Uu) * sp.sqrt( 2*self.pprime_Fmin / ((3+self.nu_U)*(1-self.Q_U)*self.rho_U)) 
        return n_g
    
    def E12_23b_n_g_BoundarySpeed(self):
        """ n_g = 29.7*1E6 * sqrt(2*pprime_Fmin / (((D_Uu**2)*(1-Q_U**2)*rho))) 
            [n_g] in rpm:  
            [rho] in kg/mm³  
            [D_Uu] in mm
            [pprime_Fmin] in N/mm²
        """
        n_g = 29.7*1E6 * sp.sqrt( 2*self.pprime_Fmin / ((self.D_Uu**2)*(1-self.Q_U)*self.rho_U)) 
        return n_g

    def E12_24_T_n_TransmissbleTorque(self):
        """ T_n = T * (1 - (N/n_g)**2) """
        T_n = self.T * (1 - (self.N / self.n_g)**2)
        return T_n

    def E12_25_C_ConeRatio(self):
        """ C = (D_1 - D_2)/l """
        C = (self.D_1-self.D_2)/self.l 
        return C
        
    def E12_26_alpha_ConicalAngle(self):
        """ tan(alpha/2) = (D_1-D_2)/(2*l) """
        alpha = sp.atan((self.D_1-self.D_2)/(2*self.l)) / sp.pi *180
        return alpha
    
    def E12_27A1_a_min_MinPressingDist(self):
        """ a_min = (S_nmin/2) / (tan(alpha/2)) """
        a_min = (self.S_nmin/2) / sp.tan(self.alpha/2 /180*sp.pi)
        return a_min
    
    def E12_27A2_a_min_MinPressingDist(self):
        """ a_min = (Z_min + G)/2 / (tan(alpha/2)) """
        a_min = ((self.Z_min + self.G) /2) / sp.tan(self.alpha/2 /180*sp.pi)
        return a_min
    
    def E12_27B1_a_max_MaxPressingDist(self):
        """ a_min = (S_nmax/2) / (tan(alpha/2)) """
        a_min = (self.S_nmax/2) / sp.tan(self.alpha/2 /180*sp.pi)
        return a_min
    
    def E12_27B2_a_max_MaxPressingDist(self):
        """ a_min = (Z_max + G)/2 / (tan(alpha/2)) """
        a_min = ((self.Z_max + self.G) /2) / sp.tan(self.alpha/2 /180*sp.pi)
        return a_min
    
    def E12_28A_Z_min_MinPressFit(self):
        """ Z_min = (p_Fmin * D_Fgem*K)/ (E_U*cos(alpha/2)) """
        Z_min = (self.p_Fmin * self.D_Fgem * self.K ) / (self.E_U - sp.cos(self.alpha/2 /180*sp.pi))
        return Z_min
    
    def E12_28B_Z_max_MaxPressFit(self):
        """ Z_max = (p_Fmax * D_Fgem*K)/ (E_U*cos(alpha/2)) """
        Z_max = (self.p_Fmax * self.D_Fgem * self.K ) / (self.E_U - sp.cos(self.alpha/2 /180*sp.pi))
        return Z_max
    
    def E12_28_A_D_Fgem_AvergeDiameter(self):
        """ D_Fgem = (D_1+D_2)/2 """
        D_Fgem = (self.D_1 + self.D_2)/2
        return D_Fgem
    
    def E12_29_F_i_PressFitForce(self):
        """ F_i = (2*S_S*T*sin(rho_i+alpha/2)) / (D_Fgem*mu*cos(rho_i)) """
        F_i = (2*self.S_S * self.T * sp.sin((self.rho_i+self.alpha/2)/180*sp.pi)) / (self.D_Fgem*self.mu*self.rho_i)
        return F_i
    
    def E12_29_A_rho_i_PressFitFrictionAngle(self):
        """ tan(rho_i) = mu_i """
        rho_i = sp.atan(self.mu_i) /sp.pi*180
        return rho_i
    
    def E12_30_p_F_SurfacePressure(self):
        """ p_F = (F_i * cos(rho_i)*cos(alpha/2)) / (D_Fgem * pi * l * sin (rho_i+alpha/2)) """
        p_F = (self.F_i * sp.cos(self.rho_i/180*sp.pi) * sp.cos(self.alpha/2/180*sp.pi)) / (self.D_Fgem * sp.pi * self.l * sp.sin((self.rho_i+self.alpha/2)/180*sp.pi)) 
        return p_F
    
    def E12_31_p_Fmin_MinSurfacePressure(self):
        """ p_Fmin = (2 * S_S * T * cos(alpha/2)) / (D_Fgem**2 * pi * mu * l) """
        p_Fmin = (2 * self.S_S * self.T * sp.cos(self.alpha/2/180*sp.pi)) / (sp.pi * self.mu * self.l * self.D_Fgem**2)
        return p_Fmin
    
    def E12_32_T_MaxTransmissbleTorque(self):
        """ T = (Z_min * E_U * D_Fgem * pi * mu * l) / (2 * S_S * K) """
        T = (self.Z_min * self.E_U *self.D_Fgem * sp.pi * self.mu * self.l) / (2 * self.S_S * self.K)
        return T
    
    def E12_33A_T_tot_TransmissbleTorque(self):
        """ T_tot = T_Tab*f_n """
        T_tot = self.T_Tab * self.f_n
        return T_tot
    
    def E12_33b_F_atot_TotalAxialForce(self):
        """ F_atot = F_aTab * f_n """
        F_atot = self.F_aTab * self.f_n
        return F_atot
    
    def E12_34_T_res_ResultungTorque(self):
        """ T_res = sqrt(T**2 + (F_a*D_F/2)**2) """
        T_res = sp.sqrt(self.T**2 + (self.F_a * self.D_F/2)**2)
        return T_res
    
    def E12_36A_D_Uu_HubOuterDiamter(self):
        """ D_Uu = D*sqrt((R_eU+p_N*C)/(R_eU-pN+C))+d """
        D_Uu = self.D * sp.sqrt((self.R_eU+self.p_N*self.C) /(self.R_eU-self.P_N*self.C) ) + self.d
        return D_Uu
    
    def E12_36B_DIi_HollowShaftInnerDiameter(self):
        """ D_Ii = D_F*sqrt((R_eI-2*P_A*C)/R_eI)-d """
        D_Ii = self.D_F * sp.sqrt((self.R_eI-2*self.p_A*self.C)/self.R_eI)
        return D_Ii
    
    def E12_37_p_Fmin_MinContactPressureClamp(self):
        """ p_Fmin = (2*K_A*T_nom*S_S) / (pi*l_F*mu*D_f**2) * K"""
        p_Fmin = (2 * self.K_A * self.T_nom * self.S_S) / (sp.pi * self.l_F * self.mu * self.D_F**2) * self.K
        return p_Fmin
    
    def E12_38_F_Kl_CalmpingForceBolt(self):
        """ F_Kl = (2*K_A*T_nom*S_S*K) / (n*pi*D_F*mu) """
        F_Kl = (2 * self.K_A * self.T_nom * self.S_S * self.K ) /  (self.n * sp.pi * self.D_F * self.mu)
        return F_Kl
    
    def E12_39_p_F_EffectiveClampingForce(self):
        """ p_F  = n * F_VM / (D_F * l_F) """
        p_F = (self.n * self.F_VM) / (self.D_F * self.l_F)
        return p_F
    
    def E12_40_F_N_RequiredClampingForce(self):
        """ F_N = (K_A * T_nom) / (D_F * mu) """
        F_N = (self.K_A * self.T_nom) / (self.D_F * self.mu)
        return F_N
    
    def E12_41_F_Kl_RequiredClampingForceBolt(self):
        """ F_Kl = (K_A * T_nom * S_S * l_1) / (n * D_F * mu * l2) """
        F_Kl = (self.K_A * self.T_nom * self.S_S * self.l_1) / (self.n * self.D_F * self.mu * self.l_2)
        return F_Kl
    
    def E12_42_p_F_EffectiveClampingForce(self):
        """ p_F = (n * F_VM * l_2) / (D_F * l_F *l_1) """
        p_F = (self.n * self.F_VM * self.l_2) / (self.D_F * self.l_F * self.l_1)
        return p_F
    
    
        
    