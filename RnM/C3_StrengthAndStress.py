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


class StrengthAndStress:

    (_sigma_z , _sigma_zn , _sigma_n , _sigma_max , _sigma_nom , _sigma_sigmaMax , _sigma_nomSigma ,
     _alpha_k , _alpha_kSigma , _alpha_kTao , _tao_taoMax , _tao_nomTao , _sigma_E , _beta_k , _sigma_w , _sigma_wk , _n
     , _n_0 , _beta_kTest , _K_alpha , _K_alphaTest , _beta_k1 , _beta_k2 , _K_Dtd , _beta_ktD , _K_g , _K_0Sigma , _K_v
     , _K_Ds , _beta_ks , _K_0Tao , _K_Db , _beta_kb  , _k_Dt , _beta_kt) = \
    sp.symbols('sigma_z ,sigma_zn ,sigma_n ,sigma_max ,sigma_nom ,sigma_sigmaMax ,sigma_nomSigma ,alpha_k,\
               alpha_kSigma ,alpha_kTao ,tao_taoMax ,tao_nomTao ,sigma_E ,beta_k ,sigma_w ,sigma_wk ,n ,n_0 ,beta_kTest,\
               K_alpha ,K_alphaTest ,beta_k1 ,beta_k2 ,K_Dtd ,beta_ktD ,K_g ,K_0Sigma ,K_v ,K_Ds ,beta_ks ,K_0Tao ,K_Db,\
               beta_kb ,k_Dt ,beta_kt')

    listOfSymbols = {\
         _sigma_z:        'sigma_z          # [N/mm²]' \
        , _sigma_zn:       'sigma_zn        # [N/mm²]' \
        , _sigma_n:        'sigma_n         # [N/mm²]' \
        , _sigma_max:      'sigma_max       # [N/mm²] Maximum stress' \
        , _sigma_nom:      'sigma_nom       # [N/mm²] Nominal stress' \
        , _sigma_sigmaMax: 'sigma_sigmaMax  # [N/mm²]' \
        , _sigma_nomSigma: 'sigma_nomSigma  # [N/mm²]' \
        , _alpha_k:        'alpha_k         # [] Form factor to get from tables' \
        , _alpha_kSigma:   'alpha_kSigma    # []' \
        , _alpha_kTao:     'alpha_kTao      # []' \
        , _tao_taoMax:     'tao_taoMax      # [N/mm²]' \
        , _tao_nomTao:     'tao_nomTao      # [N/mm²]' \
        , _sigma_E:        'sigma_E         # [N/mm²]' \
        , _beta_k:         'beta_k          # [] Dynamic notch factor, see table 3-9 or calculate from the notch shape\
                                                 factor alpha_k'
        , _sigma_w:        'sigma_w         # [N/mm²] Long-term acceptable alternating strength of uncut polish bar' \
        , _sigma_wk:       'sigma_wk        # [N/mm²] Long-term acceptable alternating strength of notched bar'\
        , _n:              'n               # [] Support factor for the unnotched or notched construction part' \
        , _n_0:            'n_0             # [] Support factor for the unnotched or notched construction part' \
        , _beta_kTest:     'beta_kTest      # [] Experimentally determined notch factor, valid for the test rod diameter' \
        , _K_alpha:        'K_alpha         # [] Shape-dependent size factor of the part and test rod respectively\
                                                 (see 3.5.1-3.), values according to table 3-11d' \
        , _K_alphaTest:    'K_alphaTest     # [] Shape-dependent size factor of the part and test rod respectively\
                                                 (see 3.5.1-3.), values according to table 3-11d' \
        , _beta_k1:        'beta_k1         # []' \
        , _beta_k2:        'beta_k2         # []' \
        , _K_Dtd:          'K_Dtd           # [] Construction factor for tension/compression' \
        , _beta_ktD:       'beta_ktD        # []' \
        , _K_g:            'K_g             # [] Geometric size factor, see table 3-11c' \
        , _K_0Sigma:       'K_0Sigma        # [] Surface coefficient, see table 3-10' \
        , _K_v:            'K_v             # [] Surface reinforcement factor, see table 3-12' \
        , _K_Ds:           'K_Ds            # [] Construction factor for shear' \
        , _beta_ks:        'beta_ks         # []' \
        , _K_0Tao:         'K_0Tao          # [] Surface coefficient, see table 3-10' \
        , _K_Db:           'K_Db            # [] Construction factor for bending' \
        , _beta_kb:        'beta_kb         # []' \
        , _k_Dt:           'k_Dt            # [] Construction factor for torsion' \
        , _beta_kt:        'beta_kt         # []'}

    def __init__(self):

        # on initialisation all values will be set to their symbolic counterpart

        self.sigma_z = self._sigma_z
        self.sigma_zn = self._sigma_zn
        self.sigma_n = self._sigma_n
        self.sigma_max = self._sigma_max
        self.sigma_nom = self._sigma_nom
        self.sigma_sigmaMax = self._sigma_sigmaMax
        self.sigma_nomSigma = self._sigma_nomSigma
        self.alpha_k = self._alpha_k
        self.alpha_kSigma = self._alpha_kSigma
        self.alpha_kTao = self._alpha_kTao
        self.tao_taoMax = self._tao_taoMax
        self.tao_nomTao = self._tao_nomTao
        self.sigma_E = self._sigma_E
        self.beta_k = self._beta_k
        self.sigma_w = self._sigma_w
        self.sigma_wk = self._sigma_wk
        self.n = self._n
        self.n_0 = self._n_0
        self.beta_kTest = self._beta_kTest
        self.K_alpha = self._K_alpha
        self.K_alphaTest = self._K_alphaTest
        self.beta_k1 = self._beta_k1
        self.beta_k2 = self._beta_k2
        self.K_Dtd = self._K_Dtd
        self.beta_ktD = self._beta_ktD
        self.K_g = self._K_g
        self.K_0Sigma = self._K_0Sigma
        self.K_v = self._K_v
        self.K_Ds = self._K_Ds
        self.beta_ks = self._beta_ks
        self.K_0Tao = self._K_0Tao
        self.K_Db = self._K_Db
        self.beta_kb = self._beta_kb
        self.k_Dt = self._k_Dt
        self.beta_kt = self._beta_kt

    def calcValue(self, MyExpression, sigma_z=None ,sigma_zn=None, sigma_n=None, sigma_max=None\
                , sigma_nom=None, sigma_sigmaMax=None, sigma_nomSigma=None, alpha_k=None, alpha_kSigma=None\
                , alpha_kTao=None, tao_taoMax=None, tao_nomTao=None, sigma_E=None, beta_k=None, sigma_w=None \
                , sigma_wk=None, n=None, n_0=None, beta_kTest=None, K_alpha=None, K_alphaTest=None, beta_k1=None \
                ,beta_k2=None, K_Dtd=None, beta_ktD=None, K_g=None, K_0Sigma=None, K_v=None, K_Ds=None, beta_ks=None \
                ,K_0Tao=None, K_Db=None, beta_kb=None, k_Dt=None, beta_kt=None):
            """
            calculate specific values,
            use this function when evaluating for multiple values
            MyExpression should be the specific expression to evaluate
            """

            values = {\
                self._sigma_z: (sigma_z if sigma_z is not None else self.sigma_z) \
                , self._sigma_zn: (sigma_zn if sigma_zn is not None else self.sigma_zn) \
                , self._sigma_n: (sigma_n if sigma_n is not None else self.sigma_n) \
                , self._sigma_max: (sigma_max if sigma_max is not None else self.sigma_max) \
                , self._sigma_nom: (sigma_nom if sigma_nom is not None else self.sigma_nom) \
                , self._sigma_sigmaMax: (sigma_sigmaMax if sigma_sigmaMax is not None else self.sigma_sigmaMax) \
                , self._sigma_nomSigma: (sigma_nomSigma if sigma_nomSigma is not None else self.sigma_nomSigma) \
                , self._alpha_k: (alpha_k if alpha_k is not None else self.alpha_k) \
                , self._alpha_kSigma: (alpha_kSigma if alpha_kSigma is not None else self.alpha_kSigma) \
                , self._alpha_kTao: (alpha_kTao if alpha_kTao is not None else self.alpha_kTao) \
                , self._tao_taoMax: (tao_taoMax if tao_taoMax is not None else self.tao_taoMax) \
                , self._tao_nomTao: (tao_nomTao if tao_nomTao is not None else self.tao_nomTao) \
                , self._sigma_E: (sigma_E if sigma_E is not None else self.sigma_E) \
                , self._beta_k: (beta_k if beta_k is not None else self.beta_k) \
                , self._sigma_w: (sigma_w if sigma_w is not None else self.sigma_w) \
                , self._sigma_wk: (sigma_wk if sigma_wk is not None else self.sigma_wk) \
                , self._n: (n if n is not None else self.n) \
                , self._n_0: (n_0 if n_0 is not None else self.n_0) \
                , self._beta_kTest: (beta_kTest if beta_kTest is not None else self.beta_kTest) \
                , self._K_alpha: (K_alpha if K_alpha is not None else self.K_alpha) \
                , self._K_alphaTest: (K_alphaTest if K_alphaTest is not None else self.K_alphaTest) \
                , self._beta_k1: (beta_k1 if beta_k1 is not None else self.beta_k1) \
                , self._beta_k2: (beta_k2 if beta_k2 is not None else self.beta_k2) \
                , self._K_Dtd: (K_Dtd if K_Dtd is not None else self.K_Dtd) \
                , self._beta_ktD: (beta_ktD if beta_ktD is not None else self.beta_ktD) \
                , self._K_g: (K_g if K_g is not None else self.K_g) \
                , self._K_0Sigma: (K_0Sigma if K_0Sigma is not None else self.K_0Sigma) \
                , self._K_v: (K_v if K_v is not None else self.K_v) \
                , self._K_Ds: (K_Ds if K_Ds is not None else self.K_Ds) \
                , self._beta_ks: (beta_ks if beta_ks is not None else self.beta_ks) \
                , self._K_0Tao: (K_0Tao if K_0Tao is not None else self.K_0Tao) \
                , self._K_Db: (K_Db if K_Db is not None else self.K_Db) \
                , self._beta_kb: (beta_kb if beta_kb is not None else self.beta_kb) \
                , self._k_Dt: (k_Dt if k_Dt is not None else self.k_Dt) \
                , self._beta_kt: (beta_kt if beta_kt is not None else self.beta_kt) \
                    }

            r = MyExpression.evalf(subs=values)
            return r

    def ReOrderEquation(self, Lhand, ExpIn, Var2Ext):
        """
        Lhand: a text with the sympbol on the left hand side, written as a text e.g. 'F_t'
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


    def E3_14A_StrengthReducingFormFactor(self):
        """ alpha_k =  sigma_max / sigma_nom"""
        alpha_k = self.sigma_max / self.sigma_nom
        return alpha_k

    def E3_14B_StrengthReducingFormFactor(self):
        """ alpha_kSigma = sigma_sigmaMax / sigma_nomSigma """
        alpha_kSigma = self.sigma_sigmaMax / self.sigma_nomSigma
        return alpha_kSigma

    def E3_14C_StrengthReducingFormFactor(self):
        """ alpha_kTao = tao_taoMax / tao_nomTao"""
        alpha_kTao = self.tao_taoMax / self.tao_nomTao
        return alpha_kTao

    def E3_15A_DynamicNotchFactor(self):
        """ beta_k = sigma_w / sigma_wk"""
        beta_k = self.sigma_w / self.sigma_wk
        return beta_k

    def E3_15B_DynamicNotchFactor(self):
        """ p_gem = alpha_k / (n_0 * n)"""
        p_gem = self.alpha_k / (self.n_0 * self.n)
        return p_gem

    def E3_15C_DynamicNotchFactor(self):
        """ beta_k = beta_kTest * (K_alphaTest / K_alpha)"""
        beta_k = self.beta_kTest * (self.K_alphaTest / self.K_alpha)
        return beta_k

    def E3_15D_DynamicNotchFactor(self):
        """ beta_k <= 1 + (beta_k1 -1) + (beta_k2 -1)"""
        beta_k = 1 + (self.beta_k1 - 1) + (self.beta_k2 -1)
        return beta_k

    def E3_16A_ConstructionFactorTensionCompression(self):
        """ K_Dtd = ((beta_ktd / K_g) + (1 / K_0Sigma) -1) * (1 / K_v) """
        K_Dtd = ((self.beta_ktD / self.K_g) + (1 / self.K_0Sigma) -1) * (1 / self.K_v)
        return K_Dtd

    def E3_16B_ConstructionFactorShear(self):
        """ K_Ds = ((beta_ks / K_g) + (1 / K_0Tao -1) * (1 / K_v) """
        K_Ds = ((self.beta_ks / self.K_g) + (1 / self.K_0Tao) -1) * (1 / self.K_v)
        return K_Ds

    def E3_16C_ConstructionFactorBending(self):
        """ K_Db = ((beta_kb / K_g) + (1 / K_0Sigma -1) * (1 / K_v) """
        K_Db = ((self.beta_kb / self.K_g) + (1 / self.K_0Sigma) - 1) * (1 / self.K_v)
        return K_Db

    def E3_16D_ConstructionFactorTorsion(self):
        """ K_Dt = ((beta_kt / K_g) + (1 / K_0Tao -1) * (1 / K_v) """
        K_Dt = ((self.beta_kt / self.K_g) + (1 / self.K_0Tao) - 1) * (1 / self.K_v)
        return K_Dt

