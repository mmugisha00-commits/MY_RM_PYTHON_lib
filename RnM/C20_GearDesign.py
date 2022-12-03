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


class GearDesign:

    (_omega_1 , _i , _omega_2 , _r_n1 , _r_n2 , _r_2 , _r_1 , _k_s , _v , _F_t , _b , _d_1 , _u , _T_2 , _a , _n_s ,
     _P_out , _P_in , _P_1 , _P_2 , _T_1 , _i_tot , _nu_t , _n_tot , _nu_ZTot , _nu_DTot , _nu_LTot , _nu_z , _beta_1 ,
     _beta_2 , _rho__1 , _gama_av, _P_v  ) =  \
    sp.symbols('omega_1 ,i ,omega_2 ,r_n1 ,r_n2 ,r_2 ,r_1 ,k_s ,v ,F_t ,b ,d_1 ,u ,T_2 ,a ,n_s ,P_out ,P_in ,P_1 ,P_2 '
               ',T_1 ,i_tot ,nu_t ,n_tot ,nu_ZTot ,nu_DTot ,nu_LTot ,nu_z ,beta_1 ,beta_2 ,rho__1 ,gama_av P_v ')

    listOfSymbols = { \
        _omega_1:   'omega_1      # [rad/s]' \
        , _i:       'i            # []' \
        , _omega_2: 'omega_2      # [rad/s]' \
        , _r_n1:    'r_n1         # [mm]' \
        , _r_n2:    'r_n2         # [mm]' \
        , _r_2:     'r_2          # [mm]' \
        , _r_1:     'r_1          # [mm]' \
        , _k_s:     'k_s          # [MPa]' \
        , _v:       'v            # [m/s] circumferential velocity 𝑑_1 ⋅ 𝜋 ⋅ 𝑛_1 ∕ 60 in m/s' \
        , _F_t:     'F_t          # [N] Tangential (circumferential) force' \
        , _b:       'b            # [mm] Tooth width' \
        , _d_1:     'd_1          # [mm] Pitch circle diameter' \
        , _u:       'u            # [] Tooth ration Z_1/Z_2' \
        , _T_2:     'T_2          # [Nm] Outgoing torque' \
        , _a:       'a            # [m] Shaft distance ' \
        , _n_s:     'n_s          # [1/min]' \
        , _P_out:   'P_out        # [W]' \
        , _P_in:    'P_in         # [W]' \
        , _P_1:     'P_1          # [W]' \
        , _P_2:     'P_2          # [W]' \
        , _P_v:     'P_v          # [W] Loss of power'\
        , _T_1:     'T_1          # [Nm] Incoming Torque' \
        , _i_tot:   'i_tot        # [] Total gear ratio' \
        , _nu_t:    'nu_t         # [] Total gear efficiency' \
        , _n_tot:   'n_tot        # [] Total power loss = nu_ZTot + nu_DTot + nu_LTot' \
        , _nu_ZTot: 'nu_ZTot      # []  Power losses due to roller sliding of the tooth flanks' \
        , _nu_LTot: 'nu_LTot      # [] Power losses due to bearing friction' \
        , _nu_DTot: 'nu_DTot      # [] Power losses due to shaft seals' \
        , _nu_z:    'nu_z         # [] Gear efficiency' \
        , _beta_1:  'beta_1       # [__o] Tooth angle' \
        , _beta_2:  'beta_2       # [__O] Tooth angle' \
        , _rho__1:  'rho__1       # [__O] Wedge friction angle: for 𝜇 ≈ 0,05 … 0,01 and 𝛼𝑛 = 20° 𝜚__1 𝑏𝑒𝑐𝑜𝑚𝑒𝑠 1 ≈ 3°. . .6°' \
        , _gama_av: 'gama_av      # [__o] Mean pitch angle of the worm (chapter 23)'}

    def __init__(self):

        # on initialization all values will be set to their symbolic counterpart

        self.omega_1 = self._omega_1
        self.i = self._i
        self.omega_2 = self._omega_2
        self.r_n1 = self._r_n1
        self.r_n2 = self._r_n2
        self.r_2 = self._r_2
        self.r_1 = self._r_1
        self.k_s = self._k_s
        self.v = self._v
        self.F_t = self._F_t
        self.b = self._b
        self.d_1 = self._d_1
        self.u = self._u
        self.T_2 = self._T_2
        self.a = self._a
        self.n_s = self._n_s
        self.P_out = self._P_out
        self.P_in = self._P_in
        self.P_1 = self._P_1
        self.P_2 = self._P_2
        self.P_v = self._P_v
        self.T_1 = self._T_1
        self.i_tot = self._i_tot
        self.nu_t = self._nu_t
        self.n_tot = self._n_tot
        self.nu_ZTot = self._nu_ZTot
        self.nu_DTot = self._nu_DTot
        self.nu_LTot = self._nu_LTot
        self.nu_z = self._nu_z
        self.beta_1 = self._beta_1
        self.beta_2 = self._beta_2
        self.rho__1 = self._rho__1
        self.gama_av = self._gama_av

    def calcValue(self, MyExpression, omega_1=None ,i=None ,omega_2=None ,r_n1=None ,r_n2=None ,r_2=None ,r_1=None ,k_s=None
              ,v=None ,F_t=None ,b=None ,d_1=None ,u=None ,T_2=None ,a=None ,n_s=None ,P_out=None ,P_in=None ,P_1=None ,
              P_2=None ,P_v=None ,T_1=None ,i_tot=None ,nu_t=None ,n_tot=None ,nu_ZTot=None ,nu_DTot=None ,nu_LTot=None ,nu_z=None
              ,beta_1=None ,beta_2=None ,rho__1=None ,gama_av=None):
            """
            calculate specific values,
            use this function when evaluating for multiple values
            MyExpression should be the specific expression to evaluate
            """

            values = { \
                self._omega_1: (omega_1 if omega_1 is not None else self.omega_1) \
                , self._i: (i if i is not None else self.i) \
                , self._omega_2: (omega_2 if omega_2 is not None else self.omega_2) \
                , self._r_n1: (r_n1 if r_n1 is not None else self.r_n1) \
                , self._r_n2: (r_n2 if r_n2 is not None else self.r_n2) \
                , self._r_2: (r_2 if r_2 is not None else self.r_2) \
                , self._r_1: (r_1 if r_1 is not None else self.r_1) \
                , self._k_s: (k_s if k_s is not None else self.k_s) \
                , self._v: (v if v is not None else self.v) \
                , self._F_t: (F_t if F_t is not None else self.F_t) \
                , self._b: (b if b is not None else self.b) \
                , self._d_1: (d_1 if d_1 is not None else self.d_1) \
                , self._u: (u if u is not None else self.u) \
                , self._T_2: (T_2 if T_2 is not None else self.T_2) \
                , self._a: (a if a is not None else self.a) \
                , self._n_s: (n_s if n_s is not None else self.n_s) \
                , self._P_out: (P_out if P_out is not None else self.P_out) \
                , self._P_in: (P_in if P_in is not None else self.P_in) \
                , self._P_1: (P_1 if P_1 is not None else self.P_1) \
                , self._P_2: (P_2 if P_2 is not None else self.P_2) \
                , self._P_v: (P_v if P_v is not None else self.P_v) \
                , self._T_1: (T_1 if T_1 is not None else self.T_1) \
                , self._i_tot: (i_tot if i_tot is not None else self.i_tot) \
                , self._nu_t: (nu_t if nu_t is not None else self.nu_t) \
                , self._n_tot: (n_tot if n_tot is not None else self.n_tot) \
                , self._nu_ZTot: (nu_ZTot if nu_ZTot is not None else self.nu_ZTot) \
                , self._nu_DTot: (nu_DTot if nu_DTot is not None else self.nu_DTot) \
                , self._nu_LTot: (nu_LTot if nu_LTot is not None else self.nu_LTot) \
                , self._nu_z: (nu_z if nu_z is not None else self.nu_z) \
                , self._beta_1: (beta_1 if beta_1 is not None else self.beta_1) \
                , self._beta_2: (beta_2 if beta_2 is not None else self.beta_2) \
                , self._rho__1: (rho__1 if rho__1 is not None else self.rho__1) \
                , self._gama_av: (gama_av if gama_av is not None else self.gama_av)}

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

    def E20_1A_TransmissionGearRation(self):
        """ i = omega_1 / omega_2"""
        i = self.omega_1 / self.omega_2
        return i

    def E20_1B_TransmissionGearRation(self):
        """ i = r_n2 / r_n1"""
        i = self.r_n2 / self.r_n1
        return i

    def E20_1C_TransmissionGearRation(self):
        """ i = r_2 / r_1"""
        i = self.r_2 / self.r_1
        return i

    def E20_2_ForceSpeedFactorForRollerTransmissions(self):
        """ k_s/v = (3*(F_t/(b*d_1))*((u+1)/u))*(1/v) """
        p_gem = (3*(self.F_t/(self.b * self.d_1))*((self.u + 1)/self.u))*(1/self.v)
        return p_gem

    def E20_3_ForceSpeedFactorForHelicalGears(self):
        """ k_s/v = T_2/(a**3 * n_s """
        p_gem = self.T_2/(self.a**3 * self.n_s)
        return p_gem

    def E20_4A_TotalTransmissionEfficiency(self):
        """ nu_t = P_out / P_in"""
        p_gem = self.P_out / self.P_in
        return p_gem

    def E20_4B_TotalTransmissionEfficiency(self):
        """ nu_t = P_2 / P_1"""
        p_gem = self.P_2 / self.P_1
        return p_gem

    def E20_4C_TotalTransmissionEfficiency(self):
        """ nu_t = P_2 / (P_2 + P_v)"""
        p_gem = self.P_2 / (self.P_2 + self.P_v)
        return p_gem

    def E20_4D_TotalTransmissionEfficiency(self):
        """ nu_gt = (T_2 * omega_2) / (T_1 * omega_1)"""
        p_gem = (self.T_2 * self.omega_2) / (self.T_1 * self.omega_1)
        return p_gem

    def E20_4E_TotalTransmissionEfficiency(self):
        """ nu_t = T_2 / (T_1 * i_tot)"""
        p_gem = self.T_2 / (self.T_1 * self.i_tot)
        return p_gem

    def E20_5_TotalPowerLoss(self):
        """ n_tot = nu_ZTot + nu_DTot + nu_LTot"""
        p_gem = self.nu_DTot + self.nu_ZTot + self.nu_LTot
        return p_gem

    def E20_6A_BevelGearTransmissionsEfficiency(self):
        """ nu_z = (cos(beta_2 + rho__1) * cos(beta_1)) / (cos(beta_1 + rho__1) * cos(beta_2))"""
        p_gem = (sp.cos(self.beta_2 + self.rho__1) * sp.cos(self.beta_1)) / (sp.cos(self.beta_1 + self.rho__1) * sp.cos(self.beta_2))
        return p_gem

    def E20_6B_BevelGearTransmissionsEfficiency(self):
        """ nu_Z = tan(beta_1 - rho__1) / tan(beta_1)"""
        p_gem = sp.tan(self.beta_1 - self.rho__1) / sp.tan(self.beta_1)
        return p_gem

    def E20_7A_DrivingWormGearEfficiency(self):
        """ nu_z = tan(gama_av) / tan(gama_av + rho__1)"""
        p_gem = sp.tan(self.gama_av) / sp.tan(self.gama_av + self.rho__1)
        return p_gem

    def E20_7A_DrivenWormWheelGearEfficiency(self):
        """ nu_z__1 = tan(gama_av - rho__1) / tan(gama_av)"""
        p_gem = sp.tan(self.gama_av - self.rho__1) / sp.tan(self.gama_av)
        return p_gem