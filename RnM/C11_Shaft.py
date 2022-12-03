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


class Shaft:
    
    
    #create list of symbols to be used in formula's
    (_sigma_bToel, _d , _T , _tau_max , _d_u , _d_i, _k , _M_v , _M_b , _sigma_max, _phi, _T_nom\
     , _P , _n , _T_eq , _K_A, _l , _tau_t , _r , _G , _I_p , _f_res , _f_x , _f_y , _alpha_x\
     , _alpha_y, _alpha_res, _f_A , _F_A , _f_B , _F_B , _E , _a, _a_1 , _a_2 , _a_3\
     , _d_a1 , _d_a2 , _d_a3 , _d_b1 , _d_b2 , _d_b3, _b_1 , _b_2 , _b_3 , _f\
     , _alpha , _alphaprime , _beta
     ,_betaprime , _omega_k , _c , _m , _n_k , _n_kb, _T_1, _c_t , _J , _n_kt , _J_1 , _J_2  ) =  \
    sp.symbols('sigma_bToel, d ,T ,tau_max ,d_u , d_i ,k ,M_v ,M_b ,sigma_max ,phi,T_nom'\
                           +',P ,n ,T_eq ,K_A,l ,tau_t ,r ,G ,I_p ,f_res ,f_x ,f_y' \
                           +',alpha_x ,alpha_y, alpha_res,f_A ,F_A ,f_B ,F_B ,E ,a ,a_1 ,a_2 ,a_3' \
                           +',d_a1 ,d_a2 ,d_a3 ,d_b1 ,d_b2 ,d_b3 '\
                           +',b_1 ,b_2 ,b_3 ,f ,alpha ,alphaprime ,beta ,betaprime ,omega_k' \
                           +',c ,m ,n_k ,n_kb, T_1 ,c_t ,J ,n_kt ,J_1 ,J_2')
    
    #create dictionary of symbols to be used by help function
    
    listOfSymbols = {     
#format--> _symbol: 'symbol     # [SI unit(if any)] info, {tables}
          _sigma_bToel:'sigma_bToel  # [N/mm²] permissible stress, equation {3.26}'  \
          ,_d:         'd            # [mm] Minimum diameter'\
          ,_T:         'T            # [N*m] The greatest torque to be transmitted by the shaft'\
          ,_tau_max:   'tau_max      # [N/m**2] Permissible torsional stress according to equation {3.26}'\
          ,_d_u:       'd_u          # [mm] Outside diameter'\
          ,_d_i:       'd_i          # [mm] Inside diameter'
          ,_k:         'k            # [] Diameter ratio d_i/d/d_u, equation {11.3}'\
          ,_M_v:       'M_v          # [N*m] Moment of comparison (imaginary bending moment)'\
          ,_M_b:       'M_b          # [N*m] Bending moment for cross section in danger'\
          ,_sigma_max: 'sigma_max    # [N/m**2] permissible stress for the load cases present, equation {11.1}'\
          ,_phi:       'phi          # [] Factor in the calculation of the load ratio; 𝜑 = 1,73'\
          ,_T_nom:     'T_nom        # [N*m] nominal torsion moment'\
          ,_P:         'P            # [kW] Largest transferable nominal power'\
          ,_n:         'n            # [min**-1] at the rated power 𝑃 corresponding (smallest) speed' \
          ,_T_eq:      'T_eq         # [N*m]equivalent torsion moment'\
          ,_K_A:       'K_A          # [] Operating factor**2 to take into account the influence of dynamic processes according to table {3-5}'\
          ,_l:         'l            # [mm] Shaft length '\
          ,_tau_t:     'tau_t        # [N/mm**2] Torsional stress'\
          ,_r:         'r            # [mm] Radius of the shaft'\
          ,_G:         'G            # [N/mm**2] Shear modulus'\
          ,_T_1:       'T_1          # [N*mm] Torsion moment in Nmm eq{11.1}'
          ,_I_p:       'I_p          # [mm**4] Polar surface moment of inertia'\
          ,_f_res:     'f_res        # []Resulting deflection, table {11-6}'\
          ,_f_x:       'f_x          # [] Deflection in x direction'\
          ,_f_y:       'f_y          # [] Deflection in y direction'\
          ,_alpha_x:   'alpha_x      # [°] Angular deflection in x direction'\
          ,_alpha_y:   'alpha_y      # [°] Angluar deflection in y direction'\
          ,_alpha_res: 'alpha_res    # [°] Resulting angular deflection {11-6}'
          ,_f_A:       'f_A          # [] Deflection f under the load F_A'\
          ,_F_A:       'F_A          # [] Load F_A'\
          ,_f_B:       'f_B          # [] Deflection f under the load F_B'\
          ,_F_B:       'F_B          # [] Load F_A'\
          ,_E:         'E            # [N/m**2] Youngs modulus '\
          ,_a:         'a            # []'\
          ,_a_1:       'a_1          # [] '\
          ,_a_2:       'a_2          # []'\
          ,_a_3:       'a_3          # []'\
          ,_d_a1:      'd_a1         # [] Shaft diameter'\
          ,_d_a2:      'd_a2         # [] Shaft diameter'\
          ,_d_a3:      'd_a3         # [] Shaft diameter'\
          ,_d_b1:      'd_b1         # [] Shaft diameter'\
          ,_d_b2:      'd_b2         # [] Shaft diameter'\
          ,_d_b3:      'd_b3         # [] Shaft diameter'\
          ,_b_1:       'b_1          # []'\
          ,_b_2:       'b_2          # []'\
          ,_b_3:       'b_3          # []'\
          ,_f:         'f            # [] Deflection'\
          ,_alpha:     'alpha        # []'\
          ,_alphaprime:'alphaprime   # [°]  The angle of inclination of the taps in the bearings'\
          ,_beta:      'beta         # []'\
          ,_betaprime: 'betaprime    # [°]  The angle of inclination of the taps in the bearings'\
          ,_omega_k:   'omega_k      # [s**-1] Natural frequency (critical angular velocity) '\
          ,_c:         'c            # [] Spring constant for elastic bending'\
          ,_m:         'm            # [] Mass of the spinning disk'\
          ,_n_k:       'n_k          # [min**-1] The bending-critical speed'\
          ,_n_kb:      'n_kb         # [min**-1] The bending-critical speed for bearing and drive shafts'
          ,_c_t:       'c_t          # [] Torsion spring constant from 𝑐𝑡 = 𝐼𝑝 ⋅ 𝐺 ∕l'\
          ,_J:         'J            # [kg*m**2] Moment of inertia (mass moment 2nd degree) for solid cylinders (drive shafts, discs):𝐽 = (1 ∕ 8) ⋅ 𝑚 ⋅ (𝑑2)'\
          ,_n_kt:      'n_kt         # [] torsion critical rotational velocity '\
          ,_J_1:       'J_1          # [] Moment of inertia (mass moment 2nd degree) as in eq {11.32} '\
          ,_J_2:       'J_2          # [] Moment of inertia (mass moment 2nd degree) as in eq {11.32}'\
                     }

    def __init__(self):
        
        # on initialisation all values will be set to their symbolic couterpart
        
        self.sigma_bToel=self._sigma_bToel
        self.d=self._d
        self.T=self._T
        self.tau_max=self._tau_max
        self.d_u=self._d_u
        self.d_i=self._d_i
        self.k=self._k
        self.M_v=self._M_v
        self.M_b=self._M_b
        self.sigma_max=self._sigma_max
        self.phi=self._phi
        self.T_nom=self._T_nom
        self.P=self._P
        self.n=self._n
        self.T_eq=self._T_eq
        self.K_A=self._K_A
        self.l=self._l
        self.tau_t=self._tau_t
        self.r=self._r
        self.G=self._G
        self.T_1=self._T_1
        self.I_p=self._I_p
        self.f_res=self._f_res
        self.f_x=self._f_x
        self.f_y=self._f_y
        self.alpha_x=self._alpha_x
        self.alpha_y=self._alpha_y
        self.alpha_res=self._alpha_res
        self.f_A=self._f_A
        self.F_A=self._F_A
        self.f_B=self._f_B
        self.F_B=self._F_B
        self.E=self._E
        self.a=self._a
        self.a_1=self._a_1
        self.a_2=self._a_2
        self.a_3=self._a_3
        self.d_a1=self._d_a1
        self.d_a2=self._d_a2
        self.d_a3=self._d_a3
        self.d_b1=self._d_b1
        self.d_b2=self._d_b2
        self.d_b3=self._d_b3
        self.b_1=self._b_1
        self.b_2=self._b_2
        self.b_3=self._b_3
        self.f=self._f
        self.alpha=self._alpha
        self.alphaprime=self._alphaprime
        self.beta=self._beta
        self.betaprime=self._betaprime
        self.omega_k=self._omega_k
        self.c=self._c
        self.m=self._m
        self.n_k=self._n_k
        self.n_kb=self._n_kb
        self.c_t=self._c_t
        self.J=self._J
        self.n_kt=self._n_kt
        self.J_1=self._J_1
        self.J_2=self._J_2
                                  
    def CalcValue(self, MyExpression, sigma_bToel=None, d=None ,T=None ,tau_max=None ,d_u=None, d_i=None\
        ,k=None ,M_v=None ,M_b=None ,sigma_max=None ,phi=None\
        ,T_nom=None ,P=None ,n=None ,T_eq=None ,K_A=None,l=None ,tau_t=None ,r=None ,G=None, T_1=None ,I_p=None \
        ,f_res=None ,f_x=None ,f_y=None ,alpha_x=None ,alpha_y=None, alpha_res=None\
        ,f_A=None ,F_A=None ,f_B=None ,F_B=None ,E=None  ,a=None ,a_1=None\
        ,a_2=None ,a_3=None,d_a1=None ,d_a2=None ,d_a3=None ,d_b1=None ,d_b2=None ,d_b3=None,b_1=None \
        ,b_2=None ,b_3=None ,f=None ,alpha=None ,alphaprime=None \
        ,beta=None ,betaprime=None ,omega_k=None ,c=None ,m=None \
        ,n_k=None ,n_kb=None,c_t=None ,J=None ,n_kt=None ,J_1=None ,J_2=None ):
        """
        calculate specific values, 
        use this function when evaluating for multiple values
        MyExpression should be the specific expression to evaluate
        """

        values = {        \
                          self._sigma_bToel:(sigma_bToel if sigma_bToel is not None else self._sigma_bToel)\
                          ,self._d:(d if d is not None else self.d)\
                          ,self._T:(T if T is not None else self.T)\
                          ,self._tau_max:(tau_max if tau_max is not None else self.tau_max)\
                          ,self._d_u:(d_u if d_u is not None else self.d_u)\
                          ,self._d_i:(d_i if d_i is not None else self.d_i)\
                          ,self._k:(k if k is not None else self.k)\
                          ,self._M_v:(M_v if M_v is not None else self.M_v)\
                          ,self._M_b:(M_b if M_b is not None else self.M_b)\
                          ,self._sigma_max:(sigma_max if sigma_max is not None else self.sigma_max)\
                          ,self._phi:(phi if phi is not None else self.phi)\
                          ,self._T_nom:(T_nom if T_nom is not None else self.T_nom)\
                          ,self._P:(P if P is not None else self.P)\
                          ,self._n:(n if n is not None else self.n)\
                          ,self._T_eq:(T_eq if T_eq is not None else self.T_eq)\
                          ,self._K_A:(K_A if K_A is not None else self.K_A)\
                          ,self._l:(l if l is not None else self.l)\
                          ,self._tau_t:(tau_t if tau_t is not None else self.tau_t)\
                          ,self._r:(r if r is not None else self.r)\
                          ,self._G:(G if G is not None else self.G)\
                          ,self._T_1:(T_1 if T_1 is not None else self.T_1)
                          ,self._I_p:(I_p if I_p is not None else self.I_p)\
                          ,self._f_res:(f_res if f_res is not None else self.f_res)\
                          ,self._f_x:(f_x if f_x is not None else self.f_x)\
                          ,self._f_y:(f_y if f_y is not None else self.f_y)\
                          ,self._alpha_x:(alpha_x if alpha_x is not None else self.alpha_x)\
                          ,self._alpha_y:(alpha_y if alpha_y is not None else self.alpha_y)\
                          ,self._alpha_res:(alpha_res if alpha_res is not None else self.alpha_res)\
                          ,self._f_A:(f_A if f_A is not None else self.f_A)\
                          ,self._F_A:(F_A if F_A is not None else self.F_A)\
                          ,self._f_B:(f_B if f_B is not None else self.f_B)\
                          ,self._F_B:(F_B if F_B is not None else self.F_B)\
                          ,self._E:(E if E is not None else self.E)\
                          ,self._a:(a if a is not None else self.a)\
                          ,self._a_1:(a_1 if a_1 is not None else self.a_1)\
                          ,self._a_2:(a_2 if a_2 is not None else self.a_2)\
                          ,self._a_3:(a_3 if a_3 is not None else self.a_3)\
                          ,self._d_a1:(d_a1 if d_a1 is not None else self.d_a1)\
                          ,self._d_a2:(d_a2 if d_a2 is not None else self.d_a2)\
                          ,self._d_a3:(d_a3 if d_a3 is not None else self.d_a3)\
                          ,self._d_b1:(d_b1 if d_b1 is not None else self.d_b1)\
                          ,self._d_b2:(d_b2 if d_b2 is not None else self.d_b2)\
                          ,self._d_b3:(d_b3 if d_b3 is not None else self.d_b3)\
                          ,self._b_1:(b_1 if b_1 is not None else self.b_1)\
                          ,self._b_2:(b_2 if b_2 is not None else self.b_2)\
                          ,self._b_3:(b_3 if b_3 is not None else self.b_3)\
                          ,self._f:(f if f is not None else self.f)\
                          ,self._alpha:(alpha if alpha is not None else self.alpha)\
                          ,self._alphaprime:(alphaprime if alphaprime is not None else self.alphaprime)\
                          ,self._beta:(beta if beta is not None else self.beta)\
                          ,self._betaprime:(betaprime if betaprime is not None else self.betaprime)\
                          ,self._omega_k:(omega_k if omega_k is not None else self.omega_k)\
                          ,self._c:(c if c is not None else self.c)\
                          ,self._m:(m if m is not None else self.m)\
                          ,self._n_k:(n_k if n_k is not None else self.n_k)\
                          ,self._n_kb:(n_kb if n_kb is not None else self.n_kb)\
                          ,self._c_t:(c_t if c_t is not None else self.c_t)\
                          ,self._J:(J if J is not None else self.J)\
                          ,self._n_kt:(n_kt if n_kt is not None else self.n_kt)\
                          ,self._J_1:(J_1 if J_1 is not None else self.J_1)\
                          ,self._J_2:(J_2 if J_2 is not None else self.J_2)\
                            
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

    def E11_1_MinDiamter(self):
        """ d > cbrt((32*M_b)/(pi*sigma_btoel))"""
        d = sp.cbrt((32*self.M_b)/(sp.pi*self.sigma_bToel))
        return d

    def E11_2_MinOuterDiameter(self):
        """ d_u > cbrt((32*M_b)/(pi*(1-k**4)*sigma_bToel))"""
        d_u = sp.cbrt((32*self.M_b)/(sp.pi*(1-self.k**4)*self.sigma_bToel))
        return d_u

    def E11_3_InnerDiameter(self):
        """ d_i < k*d_u"""  
        d_i = self.k*self.d_u
        return d_i      

    def E11_4_MinDiameter(self):
        """  d = cbrt((32*M_b)/(pi*sigma_bToel) 
        note: no specific variables for diameter at a given location, nor bending moment at given location are provided"""
        d = sp.cbrt((32*self.M_b)/(sp.pi*self.sigma_bToel))
                               
    def E11_5A_MinDiameter(self):
        """ d=cbrt((16T)/pi*tau_max) """
        d = sp.cbrt(16*self.T)/(sp.pi*self.tau_max)
        return d
    
    def E11_5B_MinDiameter(self):
        """ d= 1.72cbrt((T)/pi*tau_max * F_N) """
        d = 1.72*sp.cbrt(self.T/self.tau_max)
        return d
    
    def E11_6A_OutsideDiameter(self):
        """ d_u=cbrt(16T/(pi*(1-4k^4)*tautmax)) """
        d_u = sp.cbrt(16*self.T/(sp.pi*(1-(self.k)**4)*self.tau_max))
        return d_u
    
    def E11_6B_OutsideDiameter(self):
        """ d_u=1.72*cbrt(16T/((1-4k^4)*tautmax)) """
        d_u = 1.72*sp.cbrt(16*self.T/((1-(self.k)**4)*self.tau_max))
        return d_u
    
    def E11_7A_MomentOfComparison(self):
        """M_v=sqrt(M_b**2+.75(sigma_max/(phi*tau_max)*T)**2) """
        M_v=sp.sqrt(self.M_b**2+0.75*(self.sigma_max*self.T/(self.phi*self.tau_max))**2)
        return M_v
    
    def E11_7B_MomentOfComparison(self):
        """M_v=sqrt(M_b**2+(sigma_max) """
        M_v=sp.sqrt(self.M_b**2+(self.sigma_max*self.T/(2*self.tau_max))**2)
        return M_v
    
    def E11_8A_DiameterShaftCircularCross(self):
        """d=cbrt(32Mv/(pi*sigmabmax))"""
        d=sp.cbrt((32*self.M_v)/(sp.pi*self.sigma_max))
        return d
    
    def E11_8B_DiameterShaftCircularCross(self):
        """d=2.17*cbrt(Mv/sigmabmax)"""
        d=2.17*sp.cbrt(self.M_v/self.sigma_max)
        return d
    
    def E11_9A_OutsideDiameterHollowShaft(self):
        """d_u=cbrt(32Mv/(pi*(1-k**4)*sigmabmax))"""
        d_u=sp.cbrt(32*self.M_v/(sp.pi*(1-self.k**4)*self.sigma_max))
        return d_u
    
    def E11_9B_OutsideDiameterHollowShaft(self):
        """d_u=2.17*cbrt(Mv/((1-k**4)*sigmabmax))"""
        d_u=2.17*sp.cbrt(self.M_v/((1-self.k**4)*self.sigma_max))
        return d_u
    
    def E11_10A_TorsionalMoments(self):
        """T_nom=P/(2*pi*n)"""
        T_nom=self.P/(2*sp.pi*self.n)
        return T_nom
    
    def E11_10B_TorsionalMoments(self):
        """T_nom=9550*P/n"""
        T_nom=9550*self.P/self.n
        return T_nom
    
    def E11_11A_TorsionalMoments(self):
        """T_nom=K_A*T_nom"""
        T_eq=self.K_A*self.T_nom
        return T_eq
    
    def E11_11B_TorsionalMoments(self):
        """T_eq=9550*P/n"""
        T_eq=9550*self.K_A*self.P/self.n
        return T_eq
    
    def E11_18A_AngleOfTorsion(self):
        """ phi= 180°/pi*l*tao_t/(r*G)"""
        phi=180/sp.pi*self.l*self.tau_t/(self.r*self.G)
        return phi
    
    def E11_18B_AngleOfTorsion(self):
        """ phi= 180°/pi*T*l/(G*I_p)"""
        phi=180/sp.pi*self.T*self.l/(self.G*self.I_p)
        return phi
    
    def E11_19A_GlobalShaftDiameter(self):
        """ d=2.32*(T)**0.25"""
        d=2.32*self.T**0.25
        return d
    
    def E11_19B_GlobalShaftDiameter(self):
        """ d=129*(K_A*P/n)**0.25"""
        d=129*(self.K_A*self.P/self.n)**0.25
        return d
    
    def E11_20_TorsionAngle(self):
        """ phi=180/pi*32*T/(pi*G)*SUM(l/d**4)"""
        phi= 0 #180/sp.pi*32*self.T/(sp.pi*self.G)*self.SUM(self.l/self.d**4)
        #!!!!!! SUM TO BE IMPLEMENTED
        return phi
    
    def E11_21_ResultingDeflection(self):
        """ f_res=sqrt(fx**2+fy**2"""
        f_res= sp.sqrt(self.f_x**2+self.f_y**2)
        return f_res
    
    def E11_22_ResultingDeflectionAngle(self):
        """ a_res=sqrt(a_x**2+a_y**2"""
        alpha_res= sp.sqrt(self.alpha_x**2+self.alpha_y**2)
        return alpha_res
    
    def E11_23_DeflectionUnderF(self):
        """ f_A=6.79*F_A/E*SUM(a_1/d)"""
        (a,i)=sp.symbols('a,i')
        f_A= 0 #6.79*self.F_A/self.E * sp.summation((a(i-1)**3-a(i)**3)/a(i)**4 , (i,1,len(self.a)))  
        # !!!!!!!!!!!!!! "*SUM(self.a_1**3/self.d_a1**3+(self.a_2**3-self.a_1**3)/self.d_a2**3+...+(self.a_n**3-self.a_n-1**3)/self.d_an**3)"    #SUM TO BE IMPLEMENTED //a_n, d_an not defined
        return f_A
    
    def E11_24_DeflectionUnderF(self):
        """ f_A=6.79*F_A/E*SUM(a_1/d)"""
        f_B=6.79*self.F_B/self.E, "*SUM(self.b_1**3/self.d_b1**3+(self.b_2**3-self.b_1**3)/self.d_b2**3+...(self.b_n**3-self.b_n-1**3)/self.d_bn**3)"    #SUM TO BE IMPLEMENTED //b_n, d_bn not defined
        return f_B
    
    def E11_25_DeflectionUnderF(self):
        """ f=f_A+a/l*(f_B-f_A)"""
        f=self.f_A+self.a/self.l*(self.f_B-self.f_A)
        return f
    
    def E11_26A_AngleOfInclination(self):
        """  """
        alphaprime=10.19*self.F_A/self.E, "*SUM(self.a_1**2/self.d_a1**4+(self.a_2**2-self.a_1**2)/self.d_a2**4+...+(self.a_n**2-self.a_n-1**2)/self.d_an**4)"  #SUM TO BE IMPLEMENTED //a_n, d_an not defined
        return alphaprime
    
    def E11_26B_AngleOfInclination(self):
        """  """
        betaprime=10.19*self.F_A/self.E, "*SUM(self.b_1**2/self.d_b1**4+(self.b_2**2-self.b_1**2)/self.d_b2**4+...+(self.b_n**2-self.b_n-1**2)/self.d_bn**4)"   #SUM TO BE IMPLEMENTED //b_n, d_bn not defined
        return betaprime
    
    def E11_27A_AngleOfInclination(self):
        """ alpha=alphaprime+(f_B-f_A)/l """
        alpha=self.alphaprime+(self.f_B-self.f_A)/self.l
        return alpha
    
    def E11_27B_AngleOfInclination(self):
        """  beta=betaprime-(f_B-f_A)/l """
        beta=self.betaprime-(self.f_B-self.f_A)/self.l
        return beta
    
    def E11_28_NaturalFrequency(self):
        """ omega_k= sp.sqrt(c/m) """
        omega_k= sp.sqrt(self.c/self.m)
        return omega_k
    
    def E11_29_NaturalFrequency(self):
        """ =946*sqrt(f^-1)"""
        n_k=946*sp.sqrt(1/self.f)
        return n_k
    
    def E11_30_BendingCritSpeed(self):
        """  """
        n_kb=self.k*946*sp.sqrt(1/self.f)
        return n_kb
    
    def E11_31_ShaftAngularSpeed(self):
        """  """
        omega_k="(sp.sqrt(SUM(1/self.omega_k0**2+1/self.omega_k1**2...1*omega_kn**2))**-1"   #SUM TO BE IMPLEMENTED Omega#'s are not defined (wk0,wk1 etc.)
        return omega_k
    
    def E11_32_EigenCircleFrequency(self):
        """ omega_k=sqrt(c_t/J) """
        omega_k=sp.sqrt(self.c_t/self.J)
        return omega_k
    
    def E11_33A_RotationalVelocity(self):
        """ n_kt=30/pi*sqrt(c_t/T) """
        n_kt=30/sp.pi*sp.sqrt(self.c_t/self.T)
        return n_kt
        
    def E11_33B_RotationalVelocity(self):
        """ n_kt=72.3*sp.sqrt(T/(phi*J)) """
        n_kt=72.3*sp.sqrt(self.T/(self.phi*self.J))
        return n_kt
    
    def E11_34_EigenCircleFrequency (self):
        """ omega_k=c_t*(1/J_1+1/J_2) """
        omega_k=self.c_t*(1/self.J_1+1/self.J_2)
        return omega_k
    
    def E11_35A_TorsionCritVelocity (self):
        """ n_kt=30/pi*sqrt(c_t*(1/J_1+1/J_2)) """
        n_kt=30/sp.pi*sp.sqrt(self.c_t*(1/self.J_1+1/self.J_2))
        return n_kt
    
    def E11_35B_TorsionCritVelocity (self):
        """ n_kt=72.3*sqrt(T/self.phi*(1/J_1+1/J_2)) """
        n_kt=72.3*sp.sqrt(self.T/self.phi*(1/self.J_1+1/self.J_2))
        return n_kt
    
    
    
    
    

    





    
    
        
        
