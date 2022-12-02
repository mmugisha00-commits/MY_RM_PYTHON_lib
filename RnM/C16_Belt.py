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


class Belt:
    
    #create list of symbols to be used in formula's
    (_F_t, _F_N, _mu, _muprime, _alpha \
     , _F_1, _F_2 \
     , _m, _beta_1 \
     , _kappa  \
     , _F_c, _A_S, _rho, _v\
     , _F_a, _F_a0, _k \
     , _psi, _v_1, _v_2\
     , _i, _d_1, _d_2, _t\
     , _sigma_1 , _sigma_2 , _sigma_b , _sigma_c , _sigma_N , _sigma_tot , _sigma_max , _sigma_S , _E_b\
     , _b, _e, _P, _Pprime, _K_A, _T_nom, _v_opt\
     , _d_dg , _d_dk , _z_g , _z_k , _beta_k , _eprime, _eprime_LL , _eprime_UL , _p , _L_d , _L , _Lprime , _x , _y , _bprime  \
     , _Fprime_t , _P_N , _U_z , _c_1 , _c_2 , _P_spec , _T_max , _T_spec , _epsilon_1 , _epsilon_2 , _k_1 , _epsilon_tot, _z, _z_i  \
     , _d_w , _d_d , _h_b , _n , _zz, _f_B , _F_max , _n_1 , _n_2 , _T_1 , _T_2 , _eta) =  \
    sp.symbols('F_t, F_N, mu, muprime, alpha'\
                +',F_1,F_2,k'\
                +',m,beta_1'\
                +',kappa'\
                +',F_c,A_S,rho,v'\
                +',F_a, F_a0'\
                +',psi, v_1, v_2'\
                +',i, d_1, d_2, t'\
                +',sigma_1 ,sigma_2 ,sigma_b ,sigma_c ,sigma_N ,sigma_tot ,sigma_max ,sigma_S ,E_b'\
                +', b, e, P, Pprime, K_A, T_nom, v_opt '\
                +',d_dg ,d_dk ,z_g ,z_k ,beta_k ,eprime ,eprime_LL ,eprime_UL ,p ,L_d ,L ,Lprime ,x ,y ,bprime '\
                +',Fprime_t ,P_N ,U_z ,c_1 ,c_2 ,P_spec ,T_max ,T_spec ,epsilon_1 ,epsilon_2 ,k_1 ,epsilon_tot,z,z_i '\
                +',d_w ,d_d ,h_b ,n ,zz, f_B ,F_max ,n_1 ,n_2 ,T_1 ,T_2 ,eta ')
    
    #create dictionary of symbols to be used by help function
    listOfSymbols = {\
          _F_t:        'F_t          # [N] the minimal frictional force needed'\
          ,_F_N:       'F_N          # [N] normal force needed'\
          ,_mu:        'mu           # [] friction coeficient {table 16-1}'\
          ,_muprime:     'muprime        # [] muprime corrected friction coefficient cfr equation 16.1'\
          ,_alpha:     'alpha        # [°] wedge angle of V belt, {table 16-13 & 16-14}'\
          ,_F_1:       'F_1          # [N] the force in the pulling part of the belt'\
          ,_F_2:       'F_2          # [N] the force in the "free" part of hte belt '\
          ,_m:         'm            # [] belt force ratio'\
          ,_beta_1 :   'beta_1       # [°] Circumferential  angle of the belt of the small disk'\
          ,_kappa:     'kappa        # [] utilisation factor'\
          ,_F_c:       'F_c          # [N] centrifugal force'\
          ,_A_S:       'A_S          # [mm²] belt cross section '\
          ,_rho:       'rho          # [kg/dm³] belt denistiy {tabel 16-1} '\
          ,_v:         'v            # [m/s] belt velosity'\
          ,_F_a:      'F_a           # [N] radial load on the axle holding the pulley, not taking centrefugal force into account'\
          ,_F_a0:     'F_a0          # [N] total radial load on the axle holding the pulley'\
          ,_k:        'k             # [] shaft load factor {tabel 16-5}'\
          ,_psi:      'psi           # [%] belt slip'\
          ,_v_1:      'v_1           # [m/s] belt speed @pulley 1 (v_1 : d_1 * pi *n_1)'\
          ,_v_2:      'v_2           # [m/s] belt speed @pulley 2 (v_2 : d_2 * pi *n_2)'\
          ,_i:        'i             # [] transmission ratio (equivalent to gear ratio in case of gears)'\
          ,_d_1:      'd_1           # [m] diameter pulling disk'\
          ,_d_2:      'd_2           # [m] diameter pulled disk'\
          ,_t:        't             # [mm] belt thickness '\
          ,_sigma_1:  'sigma_1       # [N/mm²] tension due to pulling force, side 1'\
          ,_sigma_2:  'sigma_2       # [N/mm²] tension due to pulling force, side 2'\
          ,_sigma_b:  'sigma_b       # [N/mm²] tension due to bending allong pulley'\
          ,_sigma_c:  'sigma_c       # [N/mm²] tension due to centrifugal forces'\
          ,_sigma_N:  'sigma_N       # [N/mm²] useable tension'\
          ,_sigma_tot:'sigma_tot     # [N/mm²] total tension'\
          ,_sigma_max:'sigma_max     # [N/mm²] maximum permissible tension {tabel 16-1}'\
          ,_sigma_S:  'sigma_S       # [N/mm²] additional tension due to crossing belts '\
          ,_E_b:      'E_b           # [N/mm²] ideal elasticity modulus {tabel 16-1}  '\
          ,_b:        'b             # [mm] belt width, table {tabel 16-9}'\
          ,_e:        'e             # [mm] belt length'\
          ,_P:        'P             # [W] Power to transmit (nominal value)'\
          ,_Pprime:     'Pprime          # [W] Power to transmit with integrated safety factor'\
          ,_K_A:      'K_A           # [] correction  use-factor {tabel 3-5}'\
          ,_T_nom:    'T_nom         # [Nm] nominal Torque '\
          ,_v_opt:    'v_opt         # [m/s] optimal belt speed'\
          ,_d_dg:     'd_dg          # [mm] reference diameter of larger disk, note explenation equation 16-36'\
          ,_d_dk:     'd_dk          # [mm] reference diameter of smaller disk, note explenation equation 16-36'\
          ,_z_g:      'z_g           # [] number of teeth on bigger disk, in case of toothed belt'\
          ,_z_k:      'z_k           # [] number of teeht on smaller disk, in case of toothed belt'\
          ,_beta_k:   'beta_k        # [°] Circumferential  angle of the belt of the small disk'\
          ,_eprime:     "eprime          # [mm] e': the global shaft distance"\
          ,_eprime_LL:  "eprime_LL       # [mm] lower limit on e': the global shaft distance"\
          ,_eprime_UL:  "eprime_UL       # [mm] Upper Limit on e': the global shaft distance"\
          ,_p:        'p             # [mm] pitch of the toothed belt'\
          ,_L_d:      'L_d           # [mm] belt length, normed length'\
          ,_L:        'L             # [mm] belt length, reference length'\
          ,_Lprime:     'Lprime          # [mm] belt length, theoretical length'\
          ,_x:        'x             # [mm] tensioning length'\
          ,_y:        'y             # [mm] mounting length'\
          ,_bprime:     'bprime          # [mm] belt width, theoretical length, '\
          ,_Fprime_t:   'Fprime_t         # [N/mm] specific load {tabel 16-8}'\
          ,_P_N:      'P_N            # [W] nominal power of one belt or rib, {tabel 16-15} '\
          ,_U_z:      'U_z            # [W] ratio bonus when i>1, {tabel 16-16} '\
          ,_c_1:      'c_1            # [] angle factor when beta_1 <: 180°, {tabel 16-17}'\
          ,_c_2:      'c_2            # [] length factor depending on L_d, {tabel 16-17}'\
          ,_P_spec:   'P_spec         # [W/mm] specific power toothed belt {tabel 16-20}'\
          ,_T_max:    'T_max          # [Nm] maximum torque to be transmitted '\
          ,_T_spec:   'T_spec         # [Nm/mm] specific transmissible torque {tabel 16-20}'\
          ,_epsilon_1:'epsilon_1      # [%] required stress in standstill {tabel 16-8}'\
          ,_epsilon_2:'epsilon_2      # [%] stress due to centrifugal force {tabel 16-10}'\
          ,_k_1:      'k_1            # [] belt type factor {tabel 16-6}'\
          ,_epsilon_tot:'epsilon_tot   # [%] total belt stress   '\
          ,_z:        'z              # [] number of belts'\
          ,_z_i:      'z_i            # [] number of interacting teeth'\
          ,_d_w:      'd_w            # [m] effective diameter'\
          ,_d_d:      'd_d            # [m] reference diameter'\
          ,_h_b:      'h_b            # [m] reference height '\
          ,_n:        'n              # [rpm] rotational speed'\
          ,_zz:       'zz             # [] number of disks the belt passes'\
          ,_f_B:      'f_B            # [s-1] bending frequency maximum values{tabel 16-1;16-2;16-3}'\
          ,_F_max:    'F_max          # [N] maximum permissible load toothed belt'\
          ,_n_1:      'n_1            # [rpm] rotational speed pulling disk '\
          ,_n_2:      'n_2            # [rpm] rotational speed pulled disk'\
          ,_T_1:      'T_1            # [Nm] torque @ pulling disk'\
          ,_T_2:      'T_2            # [Nm] torque @ pulled disk'\
          ,_eta:      'eta            # [%] power efficiency, during caluculations 100% efficency is assumed'\
                     }
        
    def __init__(self):
        
        # on initialisation all values will be set to their symbolic couterpart
        
        self.F_t= self._F_t
        self.F_N=self._F_N 
        self.mu=self._mu   
        self.muprime=self._muprime
        self.alpha=self._alpha
        self.F_1=self._F_1
        self.F_2=self._F_2
        self.m=self._m
        self.beta_1 = self._beta_1
        self.kappa=self._kappa
        self.F_c=self._F_c
        self.A_S=self._A_S
        self.rho=self._rho
        self.v=self._v
        self.F_a=self._F_a
        self.F_a0=self._F_a0
        self.k=self._k
        self.psi=self._psi
        self.v_1=self._v_1
        self.v_2=self._v_2
        self.i=self._i
        self.d_1=self._d_1
        self.d_2=self._d_2
        self.t=self._t
        self.sigma_1=self._sigma_1
        self.sigma_2=self._sigma_2
        self.sigma_b=self._sigma_b
        self.sigma_c=self._sigma_c
        self.sigma_N=self._sigma_N
        self.sigma_tot=self._sigma_tot
        self.sigma_max=self._sigma_max
        self.sigma_S=self._sigma_S
        self.E_b=self._E_b  
        self.b=self._b
        self.e=self._e
        self.P=self._P
        self.Pprime=self._Pprime
        self.K_A=self._K_A
        self.T_nom=self._T_nom
        self.v_opt=self._v_opt
        self.d_dg=self._d_dg
        self.d_dk=self._d_dk
        self.z_g=self._z_g
        self.z_k=self._z_k
        self.beta_k=self._beta_k
        self.eprime=self._eprime
        self.eprime_LL=self._eprime_LL
        self.eprime_UL=self._eprime_UL
        self.p=self._p
        self.L_d=self._L_d
        self.L=self._L
        self.Lprime=self._Lprime
        self.x=self._x
        self.y=self._y
        self.bprime=self._bprime
        self.Fprime_t=self._Fprime_t
        self.P_N=self._P_N
        self.U_z=self._U_z
        self.c_1=self._c_1
        self.c_2=self._c_2
        self.P_spec=self._P_spec
        self.T_max=self._T_max
        self.T_spec=self._T_spec
        self.epsilon_1=self._epsilon_1
        self.epsilon_2=self._epsilon_2
        self.k_1=self._k_1
        self.epsilon_tot=self._epsilon_tot
        self.z=self._z
        self.z_i=self._z_i
        self.d_w=self._d_w
        self.d_d=self._d_d
        self.h_b=self._h_b
        self.n=self._n
        self.zz=self._zz
        self.f_B=self._f_B
        self.F_max=self._F_max
        self.n_1=self._n_1
        self.n_2=self._n_2
        self.T_1=self._T_1
        self.T_2=self._T_2
        self.eta=self._eta
      
                                  
                                  
    def CalcValue(self, MyExpression, F_t=None, F_N=None, mu=None, muprime=None, alpha=None\
                  ,F_1=None ,F_2=None \
                  ,m=None, beta_1=None \
                  ,kappa=None\
                  ,F_c=None, A_S=None, rho=None, v=None\
                  ,F_a=None, F_a0=None, k=None\
                  ,psi=None, v_1=None, v_2=None\
                  ,i=None, d_1=None, d_2=None, t=None\
                  ,sigma_1=None,sigma_2=None,sigma_b=None,sigma_c=None,sigma_N=None,sigma_tot=None,sigma_max=None,sigma_S=None,E_b=None\
                  ,b=None, e=None, P=None, Pprime=None, K_A=None, T_nom=None, v_opt=None\
                  ,d_dg=None ,d_dk=None ,z_g=None ,z_k=None ,beta_k=None ,eprime=None, eprime_LL=None, eprime_UL=None ,p=None ,L_d=None ,L=None ,Lprime=None ,x=None ,y=None ,bprime=None\
                  ,Fprime_t=None ,P_N=None ,U_z=None ,c_1=None ,c_2=None ,P_spec=None ,T_max=None ,T_spec=None ,epsilon_1=None ,epsilon_2=None ,k_1=None ,epsilon_tot=None ,z=None , z_i=None\
                  ,d_w=None ,d_d=None ,h_b=None ,n=None ,zz=None,f_B=None ,F_max=None ,n_1=None ,n_2=None ,T_1=None ,T_2=None ,eta=None):
        """
        calculate specific values, 
        use this function when evaluating for multiple values
        MyExpression should be the specific expression to evaluate
        """

        values = {self._F_t:(F_t if F_t is not None else self.F_t)\
                  ,self._F_N:(F_N if F_N is not None else self.F_N)\
                  ,self._mu:(mu if mu is not None else self.mu)\
                  ,self._muprime:(muprime if muprime is not None else self.muprime)\
                  ,self._alpha:(alpha if alpha is not None else self.alpha)\
                  ,self._F_1:(F_1 if F_1 is not None else self.F_1)\
                  ,self._F_2:(F_2 if F_2 is not None else self.F_2)\
                  ,self._m:(m if m is not None else self.m)\
                  ,self._beta_1:(beta_1 if beta_1 is not None else self.beta_1)\
                  ,self._kappa:(kappa if kappa is not None else self.kappa)\
                  ,self._F_c:(F_c if F_c is not None else self.F_c)\
                  ,self._A_S:(A_S if A_S is not None else self.A_S)\
                  ,self._rho:(rho if rho is not None else self.rho)\
                  ,self._v:(v if v is not None else self.v)\
                  ,self._F_a:(F_a if F_a is not None else self.F_a)\
                  ,self._F_a0:(F_a0 if F_a0 is not None else self.F_a0)\
                  ,self.k:(k if k is not None else self.k)\
                  ,self._psi:(psi if psi is not None else self.psi)\
                  ,self._v_1:(v_1 if v_1 is not None else self.v_1)\
                  ,self._v_2:(v_2 if v_2 is not None else self.v_2)\
                  ,self._i:(i if i is not None else self.i)\
                  ,self._d_1:(d_1 if d_1 is not None else self.d_1)\
                  ,self._d_2:(d_2 if d_2 is not None else self.d_2)\
                  ,self._t:(t if t is not None else self.t)\
                  ,self._sigma_1:(sigma_1 if sigma_1 is not None else self.sigma_1)\
                  ,self._sigma_2:(sigma_2 if sigma_2 is not None else self.sigma_2)\
                  ,self._sigma_b:(sigma_b if sigma_b is not None else self.sigma_b)\
                  ,self._sigma_c:(sigma_c if sigma_c is not None else self.sigma_c)\
                  ,self._sigma_N:(sigma_N if sigma_N is not None else self.sigma_N)\
                  ,self._sigma_tot:(sigma_tot if sigma_tot is not None else self.sigma_tot)\
                  ,self._sigma_max:(sigma_max if sigma_max is not None else self.sigma_max)\
                  ,self._sigma_S:(sigma_S if sigma_S is not None else self.sigma_S)\
                  ,self._E_b:(E_b if E_b is not None else self.E_b)\
                  ,self._b:(b if b is not None else self.b)\
                  ,self._e:(e if e is not None else self.e)\
                  ,self._P:(P if P is not None else self.P)\
                  ,self._Pprime:(Pprime if Pprime is not None else self.Pprime)\
                  ,self._K_A:(K_A if K_A is not None else self.K_A)\
                  ,self._T_nom:(T_nom if T_nom is not None else self.T_nom)\
                  ,self._v_opt:(v_opt if v_opt is not None else self.v_opt)\
                  ,self._d_dg:(d_dg if d_dg is not None else self.d_dg)\
                  ,self._d_dk:(d_dk if d_dk is not None else self.d_dk)\
                  ,self._z_g:(z_g if z_g is not None else self.z_g)\
                  ,self._z_k:(z_k if z_k is not None else self.z_k)\
                  ,self._beta_k:(beta_k if beta_k is not None else self.beta_k)\
                  ,self._eprime:(eprime if eprime is not None else self.eprime)\
                  ,self._eprime_LL:(eprime_LL if eprime_LL is not None else self.eprime_LL)\
                  ,self._eprime_UL:(eprime_UL if eprime_UL is not None else self.eprime_UL)\
                  ,self._p:(p if p is not None else self.p)\
                  ,self._L_d:(L_d if L_d is not None else self.L_d)\
                  ,self._L:(L if L is not None else self.L)\
                  ,self._Lprime:(Lprime if Lprime is not None else self.Lprime)\
                  ,self._x:(x if x is not None else self.x)\
                  ,self._y:(y if y is not None else self.y)\
                  ,self._bprime:(bprime if bprime is not None else self.bprime)\
                  ,self._Fprime_t:(Fprime_t if Fprime_t is not None else self.Fprime_t)\
                  ,self._P_N:(P_N if P_N is not None else self.P_N)\
                  ,self._U_z:(U_z if U_z is not None else self.U_z)\
                  ,self._c_1:(c_1 if c_1 is not None else self.c_1)\
                  ,self._c_2:(c_2 if c_2 is not None else self.c_2)\
                  ,self._P_spec:(P_spec if P_spec is not None else self.P_spec)\
                  ,self._T_max:(T_max if T_max is not None else self.T_max)\
                  ,self._T_spec:(T_spec if T_spec is not None else self.T_spec)\
                  ,self._epsilon_1:(epsilon_1 if epsilon_1 is not None else self.epsilon_1)\
                  ,self._epsilon_2:(epsilon_2 if epsilon_2 is not None else self.epsilon_2)\
                  ,self._k_1:(k_1 if k_1 is not None else self.k_1)\
                  ,self._epsilon_tot:(epsilon_tot if epsilon_tot is not None else self.epsilon_tot)\
                  ,self._z:(z if z is not None else self.z)\
                  ,self._z_i:(z_i if z_i is not None else self.z_i)\
                  ,self._d_w:(d_w if d_w is not None else self.d_w)\
                  ,self._d_d:(d_d if d_d is not None else self.d_d)\
                  ,self._h_b:(h_b if h_b is not None else self.h_b)\
                  ,self._n:(n if n is not None else self.n)\
                  ,self._zz:(zz if zz is not None else self.zz)\
                  ,self._f_B:(f_B if f_B is not None else self.f_B)
                  ,self._F_max:(F_max if F_max is not None else self.F_max)\
                  ,self._n_1:(n_1 if n_1 is not None else self.n_1)\
                  ,self._n_2:(n_2 if n_2 is not None else self.n_2)\
                  ,self._T_1:(T_1 if T_1 is not None else self.T_1)\
                  ,self._T_2:(T_2 if T_2 is not None else self.T_2)\
                  ,self._eta:(eta if eta is not None else self.eta)\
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
                               
    def E16_1_FrictionForce(self,MyHelp=False):
        """ F_t = mu * F_N  """
        F_t = self.mu * self.F_N
        return F_t    
        
    def E16_1B_Set2muprime(self):
        """ muprime = mu / sin(alpha/2 * pi/180)
            be carefull when using this function
            you can easily create an unwanted loop e.g. 
            b.mu = b.E16_1B_SetMuprime  
            will create a loop because self.mu is inside of the equation itself
            solution is to add an explicit reïnitialisation to the symbol mu
            b.mu = b._mu
            b.mu = b.E16_1B_SetMuprime
        """
        muprime = self.mu / sp.sin( self.alpha/2 * sp.pi/180)
        return muprime
        
    def E16_2_CircumferenceForce(self) :
        """ F_t = F_1 - F_2 """
        F_t = self.F_1 - self.F_2
        return F_t
    
    def E16_3_Eytelwein(self):
        """ m = exp (mu*beta1) """
        m = sp.exp(self.mu *  self.beta_1 * sp.pi/180)
        return m
    
    def E16_4_CircumferenceForce(self):
        """ F_t_formula = F_1 * kappa """
        F_t = self.F_1 * self.kappa
        return F_t
        
    def E16_4B_kappa(self):
        """ kappa = (m -1) / m """
        kappa = (self.m - 1)/self.m
        return  kappa
    
    def E16_5_CentrifugalForce(self):
        """ F_c = A_S * 1E-6 * 1E3 * rho * v**2 """
        F_c = self.A_S * 1E-6 * 1E3 * self.rho * self.v**2
        return  F_c
    
    def E16_6_AxleLoad(self):  
        """ F_a = F_t *  sqrt( m**2 + 1 -2 * m * cos( beta_1 / 180 * pi ) ) / ( m - 1 ) """
        F_a = self.F_t *  sp.sqrt( self.m**2 + 1 -2 * self.m * sp.cos( self.beta_1 / 180 * sp.pi ) ) / ( self.m - 1 ) 
        return F_a
    
    def E16_6B_AxleLoad(self):
        """ F_a = k * F_t """
        F_a = self.k * self.F_t
        return F_a
    
    def E16_7_TotalAxleLoad(self):
        """ F_a0 = F_a + F_c """
        F_a0 = self.F_a + self.F_c
        return F_a0
        
    def E16_8_BeltSlip(self):
        """ psi = 100 * ( v_1 - v_2 ) / v_2 """
        psi = 100 * ( self.v_1 - self.v_2 ) / self.v_2
        return psi
        
    def E16_9_TransmissionRatio(self):
        """ i = ( d_2 + 1E-3 * t ) / (d_1 + 1E-3 * t ) * 100 / ( 100 - psi ) """
        i = ( self.d_2 + 1E-3 * self.t ) / (self.d_1 + 1E-3 * self.t ) * 100 / ( 100 - self.psi )
        return i
        
    def E16_10_TransmissionRatioApprox(self):
        """ i = d_2 / d_1 """
        i = self.d_2 / self.d_1
        return i
    
    def E16_11_TensionPulling(self):
        """ simga_1 = F_1 / A_S """
        sigma_1 = self.F_1 / self.A_S
        return sigma_1
        
    def E16_12_TensionBending(self):
        """ sigma_b = E_b * t / d_1 
            d is replaced with d_1, the smaller of the two disks
        """
        sigma_b = self.E_b * self.t / self.d_1        
        return sigma_b
        
    def E16_13A_TensionCentrifugal(self):
        """ sigma_c = F_c / A_s """
        sigma_c = self.F_c / self.A_S
        return sigma_c
        
    def E16_13B_TensionCentrifugal(self):
        """ sigma_c = rho v**2 """
        sigma_c = self.rho * self.v**2
        return sigma_c

    def E16_14_TensionTotal(self):
        """ sigma_tot = sigma_1 + sigma_b + sigma_c """
        sigma_tot = self.sigma_1 + self.sigma_b + self.sigma_c
        return sigma_tot
        
    def E16_14B1_TensionCrossingBelt(self):
        """ sigma_S = E_b * (b / e)** 2
            the value of E is set to E_b
        """
        sigma_S = self.E_b *  (self.b / self.e)**2 
        return sigma_S
    
    def E16_14B2_TensionHalfCrossingBelt(self):
        """ sigma_S = E_b * b * d_2 / (2 *e**2) 
            the value of E is set to E_b
        """
        sigma_S = self.E_b * self.b * self.d_2 / (2 * self.e**2)
        return sigma_S
        
    def E16_15A_TensionUseable(self):
        """ sigma_N = sigma_1 - sigma_2 """
        sigma_N = self.sigma_1 - self.sigma_2 
        return sigma_N
        
    def E16_15B_TensionUseable(self):
        """ simga_N = sigma_1 * kappa """
        sigma_N = self.sigma_1 * self.kappa
        return sigma_N
        
    def E16_17_TransmittablePower(self):
        """ P = (sigma_max - E_b * (t/d_1)-rho*(v**2)*E-3)*kappa*b*t*v 
            P will be calculated in W and not KW (as is inidicated in the table below the formula in the book)
        """
        P = (self.sigma_max - self.E_b * (self.t/self.d_1)-self.rho*(self.v**2)*1E-3)*self.kappa*self.b*self.t*self.v 
        return P
    
    def E16_18A_OptimalSpeed(self):
        """ v_opt = sqrt(1E3*(sigma_max-E_b*(t/d_1))/(3)*rho) """
        v_opt = sp.sqrt(1E3*(self.sigma_max-self.E_b*(self.t/self.d_1)) / (3*self.rho) )
        return v_opt
        
    def E16_18B_OptimalSpeed(self):
        """ v_opt = sqrt(1E3*(sigma_max-sigma_b)/(3*rho)) """
        v_opt = sp.sqrt(1E3*(self.sigma_max-self.sigma_b) / (3*self.rho)) 
        return v_opt
        
    def E16_19A_TransmissionRatio(self):
        """ i = d_dg / d_dk 
            applies to flat and V belts
        """
        i = self.d_dg / self.d_dk
        return i
        
    def E16_19B_TransmissionRatio(self):
        """ i = z_g/z_k 
            applies to toothed belts
        """
        i = self.z_g / self.z_k    
        return i
        
    def E16_20A_LargeDiskDiameter(self):
        """ d_dg = i * d_dk 
            applies to flat and V belts
        """
        d_dg = self.i * self.d_dk
        return  d_dg
        
    def E16_20B_LargeDiskDiameter(self):
        """ d_dg = i * p / pi * z_k 
            applies to toothed belt
        """
        d_dg = self.i * self.p / sp.pi * self.z_k
        return d_dg
        
    def E16_21A_ShaftDistanceLowerLimit(self):
        """ eprime = 0.7 * (d_dg + d_dk) 
            applies to flat and V belts
        """
        eprime_LL = 0.7 * (self.d_dg + self.d_dk)
        return eprime_LL
        
    def E16_21B_ShaftDistanceLowerLimit(self):
        """ eprime = 0.5 * (d_dg + d_dk) +15
            applies to flat and V belts
        """
        eprime_LL = 0.5 * (self.d_dg + self.d_dk) + 15
        return eprime_LL
        
    def E16_21_ShaftDistanceUpperLimit(self):
        """ eprime = 2 * (d_dg + d_dk) """
        eprime_UL = 2 * (self.d_dg + self.d_dk)
        return eprime_UL
        
    def E16_22_FinalShaftDistance(self):
        """ e = L_d/4 - pi/8 * (d_dg+d_dk) + sqrt( (L_d/4 - pi/8 * (d_dg+d_dk))**2 - ((d_dg-d_dk)**2)/8 ) """
        e = self.L_d/4 - sp.pi/8 * (self.d_dg+self.d_dk) + \
                 sp.sqrt( ((self.L_d/4 - sp.pi/8 * (self.d_dg+self.d_dk))**2)\
                          - ((self.d_dg-self.d_dk)**2)/8 )
        return e
             
    def E16_23_TheoreticalBeltLength(self):
        """ Lprime = 2 * eprime  + pi/2*(d_dg+d_dk) + ((d_dg-d_dl)**2)/(4*eprime) """
        Lprime = 2 * self.eprime\
                    + sp.pi/2*(self.d_dg+self.d_dk)\
                    + ((self.d_dg-self.d_dk)**2)/(4*self.eprime)
        return Lprime
                    
    def E16_24A_circumfranceAngle(self):
        """ beta_k = 2 * acos((d_dg - d_dk)/(2*e)) / pi * 180 
            applies to flat and V belts
        """
        beta_k = 2 * sp.acos((self.d_dg - self.d_dk)/(2*self.e)) / sp.pi * 180
        return  beta_k
        
    def E16_24B_circumfranceAngle(self):
        """ beta_k = 2 * acos(p/pi*(z_g - z_k)/(2*e)) / pi * 180 
            applies to toothed belt
        """
        beta_k = 2 * sp.acos(self.p/sp.pi*(self.z_g - self.z_k)/(2*self.e)) / sp.pi * 180
        return beta_k
    
    def E16_25A_TensioningLength(self):
        """ x = 0.03* L 
            applies to flat and V belts
        """
        x = 0.03* self.L 
        return x
        
    def E16_25B_TensioningLength(self):
        """ x = 0.005 * L 
            applies to toothed belt
        """
        x = 0.005 * self.L 
        return x
        
    def E16_26A_MountingLength(self):
        """ y = 0.015 * L
        applies to flat and V belts
        """
        y = 0.015 * self.L
        return y
        
    def E16_26B_MountingLength(self):
        """ y = 1 * p
        applies to toothed flat belt and V belts
        a minimum value of 1 is implemented, indictated to be between 1 and 2.5 times p
        """
        y = 1 * self.p
        return y
        
    def E16_27_FrictionForce(self):       
        """ F_t = Pprime / v """
        F_t = self.Pprime / self.v 
        return F_t
    
    def E16_28_BeltWidth(self):
        """ bprime = F_t /  Fprime_t 
            applies to flat belt
        """
        bprime = self.F_t / self.Fprime_t
        return bprime
        
    def E16_29_NumberOfBelts(self):
        """ z = Pprime / ( (P__N + U__z)*c_1*c_2)  
            applies to V belts an poly V belts     
        """
        z = self.Pprime / ( (self.P__N + self.U__z)*self.c_1*self.c_2) 
        return z
        
    def E16_30_NumberOfInteractingTeeth(self):
        """ z_i = z_k * beta_k / 360 """
        z_i = self.z_k * self.beta_k / 360
        return z_i
        
    def E16_31_MinimumBeltWidth(self):
        """ b >= Pprime / (z_k*z_i*T_spec) 
            applies to Toothed Belt
        """
        b = self.Pprime / (self.z_k * self.z_i * self.T_spec)
        return b
        
    def E16_32_MinimumBeltWidth(self):
        """ b >= T_max / ( z_k * z_i * T_spec)
            applies to Toothed Belt
        """
        b = self.T_max / (self.z_k * self.z_i * self.T_spec)
        return b
        
    def E16_33_AxleLoad(self):
        """ F_a = sqrt(F_1**2 + F_2**2-2*F_1*F_2*cos(beta_k)) """
        F_a = sp.sqrt(self.F_1**2 + self.F_2**2 - 2*self.F_1*self.F_2*sp.cos(self.beta_k/180*sp.pi))
        return F_a
        
    def E16_33B_AxleLoad(self):
        """ F_a = k * F_t """
        F_a = self.k * self.F_t
        return F_a
        
    def E16_34_AxleLoad(self):
        """ F_aO =(epsilon_1+epsilon2)*k_1**bprime """
        F_a0 = (self.epsilon_1 + self.epsilon_2) * self.k_1 * self.bprime
        return F_a0
        
    def E16_35_AxleLoadValeus(self):
        print("the limts on F_a0 can be found in expression 16_35")
        
    def E16_36_BeltSpeed(self):
        """ v = d_w * pi * n """
        v = self.d_w * sp.pi * self.n
        return v
        
    def E16_36B_EffectiveDiameter(self):
        """ d_w = d + t 
            applies to Extremultus belt {tabel 16-6}
        """
        d_w = self.d_d * self.t 
        return d_w

    def E16_36C_EffectiveDiameter(self):
        """ d_w = d_d + 2*h_b 
            applies to poly V belt
        """
        d_w = self.d_d + 2* self.h_b
        return d_w
        
    def E16_37_BendingFrequency(self):
        """ f_B = v * zz / L_d """
        f_B = self.v * self.zz / self.L_d
        return f_B
        
    def E16_TextA_ToothForce(self):
        """ T_max / (d_d / 2) 
            can be found after bending frequency (E16_37), in belt force section
            reference values in tabel {16-19c}
        """
        F_max = self.T_max / (self.d_d / 2)
        return F_max        

    def E16_00A_PowerToTorqueD1(self):
        """ T = P / (n_1/60*2*pi) """
        T = self.P / (self.n_1 / 60 * 2 * sp.pi)
        return T

    def E16_00B_PowerToTorqueD2(self):
        """ T = P*eta / (n_2/60*2*pi) """
        T = self.P * self.eta/ (self.n_2 / 60 * 2 * sp.pi)
        return T
        
                    
"""        
TODO
spell check 
check terminology 
test the individual expressions for correct code

"""


# # function to swiftley create new variables and add them to the code

# def add_new(listOfvar):
#     #add_new('a b c')
#     #clear the console in spyder
#     print("\033[H\033[J") 
#     varlist = listOfvar.split()
#     string = '     '
#     for s in varlist: string += ', _' + s + ' '
#     string += ' ) =  \\\n\n'
#     string += "                +'"
#     for s in varlist: string += ',' + s +' '
#     string += "')\n\n"
#     for s in varlist: string += '      ,_' +s+ ":    '" +s+ "        # []'\\\n"
#     string += '\n\n'
#     for s in varlist: string += '        self.' + s +'=self._' +s+ '\n'
#     string += '\n\n'
#     string += '                  '
#     for s in varlist: string += ',' +s+ '=None '
#     string += '\n\n'
#     for s in varlist: string += '                  ,self._' +s+ ':(' +s+ ' if ' +s+ ' is not None else self.' +s+ ')\\\n'
#     print(string)
    
    
        
        
