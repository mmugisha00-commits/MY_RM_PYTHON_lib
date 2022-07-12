# -*- codi=g: utf-8 -*-
"""
Created on Sun Dec  5 09:27:18 2021

@author: u0032080
"""

import sympy as sp
import numpy as np


def createNew(name,strOfNr,listOfvar):
    """
    this function will generate a string holding he start of new function
    listOfvar = string with variabel names, spaces split different variables
    """
    #clear the console in spyder
    print("\033[H\033[J") 
    
    #create list of variables    
    varlist = listOfvar.split()
    
    #create resulting string
    string = ''
    string += 'def ' + name + '(V2Calc,PD=False,Eq_output=False'
    for s in varlist: string += ', ' + s + '='
    string += '): \n    '
    string += '"""\n    '
    string += 'expression ' + strOfNr + ': XXXXXXX \n    '
    string += 'book R&M 6th edition \n \n    '
    string += 'V2Calc: should be a string value, expressing which parameter is the output \n    '
    string += 'e.g.: ' + name +"('" + varlist[0] +"') will XXXXXXX  \n \n    " 
    string += 'PD:           [True/False] when set to true: more details will be printed \n    '
    string += 'Eq_output:    [True/False] when set to true: the symbolic expression, and not the value, will be returned \n \n    '
    string +=  'Input/Output: \n    '
    for s in varlist: string += '    ' +s+ ':        [] \n    '
    string += ' \n    '
    string += '"""   \n \n    '
    string += '### start of code \n \n    '
    string += '##1: section to create variables to be use \n    '
    string += '# create a list of symbols to use \n    '
    string += '    # in order to have the "X" as the variables in the function call \n    '
    string += '    # it is needed to work with "_X" as the name of the symbol variables \n    ' 
    string += '(' 
    for s in varlist: string += ' _' +s+ ','
    string = string[:-1] + ') = \\\n    '
    string += "sp.symbols('"
    for s in varlist: string += ' ' +s+ ','
    string = string[:-1] + "') \n    "
    string += '# create a set of variables to be used when using sympify \n    '
    string += 'varset ={'
    for s in varlist: string += "'" +s+ "':_" +s+ ','
    string = string[:-1] + '}\n    '
    string += '# create a list, such that symbols will be replaced with values \n    '
    string += 'values = {'
    for s in varlist: string += ' _' +s+ ':' +(s if s!='pi' else 'np.pi')+ ','
    string = string[:-1] + '}\n\n\n    '
    string += '##2: section holding the expressions and definitions, including helpers \n'
    string += '# replace all YY, XXX, etc by meaningfull variablenames\n' 
    string += '# as a default the first variable of the list is used \n \n    '
    string += varlist[0]+ "_formula =  'XXXX write your fomula here XXXX'\n    "
    string += 'Exp_' +varlist[0]+ '= sp.sympify( ' +varlist[0]+ '_formula, locals = varset)\n    '
    string += 'Eq_' +varlist[0]+ ' = sp.Eq( _' +varlist[0]+ ' , Exp_' +varlist[0]+ ')\n\n    '   
    string += '##3: section reordering the expressions \n    '
    string += 'Eq2use = Eq_'  +varlist[0]+ '\n    '
    string += '# create an expression to evaluate, reordering the equation\n    '
    string += '# first solve and double checkt the lengt of the solution\n    '
    string += 'solution = sp.solve(Eq2use,sp.symbols(V2Calc))\n    '
    string += 'if len(solution) > 1: print("!!!!! solving for " +V2Calc+ " has multiple solutions !!!!!!")\n    '
    string += 'Exp_result = solution[0]\n    '
    string += 'Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)\n    '
    string += '# evaluate the expression and convert to standard float\n    '
    string += 'if Eq_output == False:\n    '
    string += '    Val_result = float(Exp_result.evalf(subs=values))\n    '
    string += '    # update the values dictionary\n    '        
    string += '    update_dic = {sp.symbols(V2Calc) : Val_result}\n    '
    string += '    values.update(update_dic)\n\n    '
    string += '##4: section to print details \n    '
    string += '# only print warnings when returning values\n    '
    string += 'if Eq_output==False:\n    '
    string += '    if PD:\n    '
    string += "        sp.pprint('requested value:  '+V2Calc+'= {0:.3e}'.format( Val_result))\n    "
    string += 'else:\n    '
    string += '    if PD:\n    '
    string += "        sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))\n\n    "
    string += '##5 retrun the proper result\n    '
    string += 'if Eq_output:\n    '
    string += '    return Eq_result\n    '
    string += 'else:\n    '
    string += '    return Val_result\n'
    string += 'testOut = ' + name + "('" +varlist[0] + "',PD=True,Eq_output=False"
    for s in varlist: string += ', ' +s+ '=  '
    string += ')\n'
    string += 'sp.pprint(testOut)'
    
    return string
# when using spider: ctrl+l will clear the console
# testOut = createNew('my_funName','16.3','a b c pi')
# print(testOut)

testOut = createNew('E_16_12_BendingStress','16.12','sigma_b t d')
print(testOut)





def E_16_1_FrictionForce(V2Calc,PD=False,Eq_output=False, F_t=1, mu=1, mu__1=0, F_N=1, alpha=0):
    """
    expression 16.1: Calculate the fritcion force
    book R&M 6th edition
    
    V2Calc: should be a string value, expressing which parameter is the output
    e.g. E_16_1_FrictionForce('F_t') would output the minimum frictional force needed  

    PD:           [True/False] when set to true more details will be print
    Eq_output:    [True/false] when set to true the symbolic, and not the value, will be returned

    input/output:
        F_t:        [N] the minimal frictional force needed
        mu:         [] friction coeficient {table 16-1}
        mu__1:      [] mu__1 != 0 will override mu and alpha
        F_N:        [N] normal force needed
        alpha:      [°] wedge angle of V belt, {table 16-13 & 16-14}
                    if mu__1 = 0 and alpha != 0 mu' will be calculated as
                    mu'=mu / (sin(alpha/2))
        

    """
     ### start of the code ###
    
    ##1 section to create variables to be use
    # create a list of symbols to use
        # in order to have the "X" as the variables in the function call
        # it is needed to work with "_X" as the name of the symbol variables
    
    (_F_t, _mu, _mu__1, _F_N, _alpha) = \
    sp.symbols ('F_t, mu, mu__1, F_N, alpha')
    # create a set of variables to be used when using sympify
    varset ={'F_t':_F_t, 'mu':_mu, 'mu__1':_mu__1, 'F_N':_F_N, 'alpha':_alpha} 
    # create a list, such that symbols will be replaced with values
    values = {_F_t:F_t, _mu:mu, _mu__1:mu__1, _F_N:F_N, _alpha:alpha}
    
    
    ##2 section holding the expressions and definitions, including helpers
    # # use mu' if needed
    # mu = mu__1 if mu__1 !=0 else mu/np.sin(np.deg2rad(alpha/2)) if alpha != 0 else mu
    # # update the values dictionary
    # update_dic = {sp.symbols('mu') : mu}
    # values.update(update_dic)
    
    F_t_formula = 'mu * F_N'    
    Exp_F_t = sp.sympify(F_t_formula, locals = varset)
    # use mu' if needed
    # mu = mu__1 if mu__1 !=0 else mu/np.sin(np.deg2rad(alpha/2)) if alpha != 0 else mu
    if mu__1 != 0:
        mu = mu__1
        Exp_mu = sp.sympify('mu__1', locals = varset)
        Exp_F_t = Exp_F_t.subs(_mu,Exp_mu)
    elif alpha != 0:
        Exp_mu = sp.sympify('mu / sin( alpha / 2 * pi / 180)', locals = varset)
        Exp_F_t = Exp_F_t.subs(_mu,Exp_mu) 
        
    Eq_F_t = sp.Eq(_F_t,Exp_F_t)
    
    ##3 section reordering the expressions   
    
    Eq2use = Eq_F_t
    # create an expression to evaluate, reordering the equation
    Exp_result = sp.solve(Eq2use,sp.symbols(V2Calc))[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)    
    # evaluate the expression and convert to standard float
    if Eq_output == False: 
        Val_result = float(Exp_result.evalf(subs=values)) 
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)
        
        
    ##4 section to print details
    # only print warnings when returning values
    if Eq_output==False:    
        if PD: 
            print('requested value:  '+V2Calc+'= {0:.2f}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))  
    
        
    ##5 retrun the proper result
    if Eq_output:
        # sp.pprint(Exp_result)
        return Eq_result
    else:
        # sp.pprint(Val_result)
        return Val_result  
# testOut=E_16_1_FrictionForce('F_t',PD=True,Eq_output=True,alpha=160,mu__1 = 0.5)
# sp.pprint(testOut)


def E_16_2_CircumferenceForce(V2Calc,PD=False,Eq_output=False, F_t=1, F_a=1, F_b=1):
    """
    expression 16.2: Calculate the circumference force F_t
    book R&M 6th edition
    
    V2Calc: should be a string value, expressing which parameter is the output
    e.g. E_16_2_CircumferenceForce('F_t',PD=False,Eq_output=False, F_t=1, F_a=1, F_b=1) would calculate the circumference force

    PD:           [True/False] when set to true more details will be print
    Eq_output:    [True/false] when set to true the symbolic, and not the value, will be returned

    input/output:
        F_t:        [N] the circumference force
        F_a:        [N] the force in the pulling part of the belt
        F_b:        [N] the force in the "free" part of hte belt  

    """
    ### start of the code ###
    
    ##1 section to create variables to be use
    # create a list of symbols to use
        # in order to have the "X" as the variables in the function call
        # it is needed to work with "_X" as the name of the symbol variables
    
    (_F_t, _F_a, _F_b) = \
    sp.symbols ('F_t, F_a, F_b')
    # create a set of variables to be used when using sympify
    varset ={'F_t':_F_t,'F_a':_F_a, 'F_b':_F_b} 
    # create a list, such that symbols will be replaced with values
    values = { _F_t:F_t,_F_a:F_a, _F_b:F_b}
    
    
    ##2 section holding the expressions and definitions, including helpers   
    F_t_formula = 'F_a - F_b'    
    Exp_F_t = sp.sympify(F_t_formula, locals = varset)
    Eq_F_t = sp.Eq(_F_t,Exp_F_t)
    ##3 section reordering the expressions   
    Eq2use = Eq_F_t
    # create an expression to evaluate, reordering the equation
    Exp_result = sp.solve(Eq2use,sp.symbols(V2Calc))[0]   
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result) 
    # evaluate the expression and convert to standard float
    if Eq_output == False: 
        Val_result = float(Exp_result.evalf(subs=values)) 
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)
        
        
    ##4 section to print details
    # only print warnings when returning values
    if Eq_output==False:    
        if PD: 
            sp.pprint('requested value:  '+V2Calc+'= {0:.2f}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))  
        
    ##5 retrun the proper result
    if Eq_output:
        # sp.pprint(Exp_result)
        return Eq_result
    else:
        # sp.pprint(Val_result)
        return Val_result   
# testOut = E_16_2_CircumferenceForce('F_t',PD=True,Eq_output=False, F_t=1, F_a=1, F_b=1) 
# sp.pprint(testOut)   
    
   
def E_16_3_Eytelwein(V2Calc,PD=False,Eq_output=False, m=1, mu=1, mu__1=0, alpha=0, beta_1 = 180):
    """
    expression 16.3: Calculate the ratio of F_1 / F_2 = (F pulling side belt)/(F pulled side)
    book R&M 6th edition
    
    V2Calc: should be a string value, expressing which parameter is the output
    e.g. E_16_3_Eytelwein('m',PD=False,Eq_output=False, m=1, mu=1, mu__1=0, alpha=0, betha = 180)  

    PD:           [True/False] when set to true more details will be print
    Eq_output:    [True/false] when set to true the symbolic, and not the value, will be returned

    input/output:
        m:          [] belt force ratio
        mu:         [] friction coeficient {table 16-1}
        mu__1:      [] mu__1 != 0 will override mu and alpha
        alpha:      [°] wedge angle of V belt, {table 16-13 & 16-14}
                    if mu__1 = 0 and alpha != 0 mu' will be calculated as
                    mu'=mu / (sin(alpha/2))
        beta_1:     [°] Circumferential  angle of the belt of the small disk       

    """
    ### start of the code ###
    
    ##1 section to create variables to be use
    # create a list of symbols to use
        # in order to have the "X" as the variables in the function call
        # it is needed to work with "_X" as the name of the symbol variables
    (_m, _mu, _mu__1, _alpha, _beta_1, _pi) = \
    sp.symbols ('m, mu, mu__1, alpha, beta_1, pi')
    # create a set of variables to be used when using sympify
    varset ={'m':_m, 'mu':_mu, 'mu__1':_mu__1, 'alpha':_alpha, 'beta_1':_beta_1, 'pi':_pi} 
    # create a list, such that symbols will be replaced with values
    values = {_m:m, _mu:mu, _mu__1:mu__1, _alpha:alpha, _beta_1:beta_1, _pi:np.pi}
    
    
    ##2 section holding the expressions and definitions, including helpers
  
    m_formula = 'exp(mu * beta_1 * pi / 180)'    
    Exp_m = sp.sympify(m_formula, locals = varset)
    # use mu' if needed
    # mu = mu__1 if mu__1 !=0 else mu/np.sin(np.deg2rad(alpha/2)) if alpha != 0 else mu
    if mu__1 != 0:
        mu = mu__1
        Exp_mu = sp.sympify('mu__1', locals = varset)
        Exp_m = Exp_m.subs(_mu,Exp_mu)
    elif alpha != 0:
        Exp_mu = sp.sympify('mu / sin( alpha / 2 * pi / 180)', locals = varset)
        Exp_m = Exp_m.subs(_mu,Exp_mu)    
    
    Eq_m = sp.Eq(_m,Exp_m)
    
    ##3 section reordering the expressions 
    Eq2use = Eq_m
    # create an expression to evaluate, reordering the equation
    Exp_result = sp.solve(Eq2use,sp.symbols(V2Calc))[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result) 
    # evaluate the expression and convert to standard float
    if Eq_output == False: 
        Val_result = float(Exp_result.evalf(subs=values)) 
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)
        
        
    ##4 section to print details
    # only print warnings when returning values
    if Eq_output==False:    
        if PD: 
            print('requested value:  '+V2Calc+'= {0:.2f}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))  
    
        
    ##5 retrun the proper result
    if Eq_output:
        # sp.pprint(Exp_result)
        return Eq_result
    else:
        # sp.pprint(Val_result)
        return Val_result  
# testOut=E_16_3_Eytelwein('m',PD=True,Eq_output=True)
# sp.pprint(testOut)    
    
def E_16_4_CircumferenceForce(V2Calc,PD=False,Eq_output=False, F_t=1, kappa=1, F_1=1, m=0):
    """
    expression 16.4: Calculate the circumfrence force based on m, or calculate kappa
    book R&M 6th edition
    
    V2Calc: should be a string value, expressing which parameter is the output
    e.g. E_16_4_CircumferenceForce('F_t',PD=False,Eq_output=False, F_t=1, kappa=1, F_1=0, m=1)  

    PD:           [True/False] when set to true more details will be print
    Eq_output:    [True/false] when set to true the symbolic, and not the value, will be returned

    input/output:
        F_t:        [N] netto cricumfrence force
        F_1:        [N] force in the belt, pulling side
        kappa:      [] utilization  factor 
        m:          [] belt force ratio
                    if m != 0 kappa will be overwritten

    """
    ### start of the code ###
    
    ##1 section to create variables to be use
    # create a list of symbols to use
        # in order to have the "X" as the variables in the function call
        # it is needed to work with "_X" as the name of the symbol variables
    (_F_t, _F_1, _kappa, _m) = \
    sp.symbols ('F_t, F_1, kappa, m')
    # create a set of variables to be used when using sympify
    varset ={'F_t':_F_t, 'F_1':_F_1, 'kappa':_kappa} 
    # create a list, such that symbols will be replaced with values
    values = {_F_t:F_t, _F_1:F_1, _kappa:kappa, _m:m}
    
    
    ##2 section holding the expressions and definitions, including helpers
  
    F_t_formula = 'F_1 * kappa'    
    Exp_F_t = sp.sympify(F_t_formula, locals = varset)
    Eq_F_t = sp.Eq(_F_t,Exp_F_t)
    # use mu' if needed
    # mu = mu__1 if mu__1 !=0 else mu/np.sin(np.deg2rad(alpha/2)) if alpha != 0 else mu
    Exp_kappa = sp.sympify('(m -1) / m', locals = varset)
    Eq_kappa = sp.Eq(_kappa, Exp_kappa)
    if m != 0:
        Eq_F_t = Eq_F_t.subs(_kappa,Exp_kappa)
     
    
    if V2Calc == 'kappa':
        Eq2use = Eq_kappa
    else:
        Eq2use = Eq_F_t


    ##3 section reordering the expressions   
    # create an expression to evaluate, reordering the equation
    Exp_result = sp.solve(Eq2use,sp.symbols(V2Calc))[0] 
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)
    # evaluate the expression and convert to standard float
    if Eq_output == False: 
        Val_result = float(Exp_result.evalf(subs=values)) 
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)
        
        
    ##4 section to print details
    # only print warnings when returning values
    if Eq_output==False:    
        if PD: 
            print('requested value:  '+V2Calc+'= {0:.2f}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))  
    
        
    ##5 retrun the proper result
    if Eq_output:
        # sp.pprint(Exp_result)
        return Eq_result
    else:
        # sp.pprint(Val_result)
        return Val_result  
# testOut=E_16_4_CircumferenceForce('F_t',PD=True,Eq_output=True, F_t=1, kappa=1, F_1=1, m=2)
# sp.pprint(testOut)  

def E_16_5_CentrifugalForce(V2Calc, PD=False, Eq_output=False, F_c=0, A_S=1, rho=1, v=1): 
    """
    expression 16.5: centrifugal force 
    book R&M 6th edition 
 
    V2Calc: should be a string value, expressing which parameter is the output 
    e.g.: E_16_5_CentrifugalForce('F_c') will result the centrifugal force  
 
    PD:           [True/False] when set to true: more details will be printed 
    Eq_output:    [True/False] when set to true: the symbolic expression, and not the value, will be returned 
 
    Input/Output: 
        F_c:        [N] centrifugal force
        A_S:        [mm²] belt cross section 
        rho:        [kg/dm³] belt denistiy {tabel 16-1} 
        v:          [m/s] belt velosity
     
    """   
 
    ### start of code 
 
    ##1: section to create variables to be use 
    # create a list of symbols to use 
        # in order to have the "X" as the variables in the function call 
        # it is needed to work with "_X" as the name of the symbol variables 
    ( _F_c, _A_S, _rho, _v) = \
    sp.symbols(' F_c, A_S, rho, v') 
    # create a set of variables to be used when using sympify 
    varset ={'F_c':_F_c,'A_S':_A_S,'rho':_rho,'v':_v}
    # create a list, such that symbols will be replaced with values 
    values = { _F_c:F_c, _A_S:A_S, _rho:rho, _v:v}


    ##2: section holding the expressions and definitions, including helpers 

 
    F_c_formula =  'A_S * 1E-6 * 1E3 * rho * v**2'
    Exp_F_c= sp.sympify( F_c_formula, locals = varset)
    Eq_F_c = sp.Eq( _F_c , Exp_F_c)

    ##3: section reordering the expressions 
    Eq2use = Eq_F_c
    # create an expression to evaluate, reordering the equation
    Exp_result = sp.solve(Eq2use,sp.symbols(V2Calc))[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)
    # evaluate the expression and convert to standard float
    if Eq_output == False:
        Val_result = float(Exp_result.evalf(subs=values))
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)

    ##4: section to print details 
    # only print warnings when returning values
    if Eq_output==False:
        if PD:
            sp.pprint('requested value:  '+V2Calc+'= {0:.3e}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))

    ##5 retrun the proper result
    if Eq_output:
        return Eq_result
    else:
        return Val_result
# testOut = E_16_5_CentrifugalForce('F_c',PD=True,Eq_output=False, F_c=1  , A_S= 1 , rho= 1 , v= 1 )
# sp.pprint(testOut)

def E_16_6_AxleLoad(V2Calc,PD=False,Eq_output=False, F_a=1, F_t=1, m=1, beta_1=150): 
    """
    expression 16.6: load on the shaft holding the pulley  
    book R&M 6th edition 
 
    V2Calc: should be a string value, expressing which parameter is the output 
    e.g.: E_16_6_AxleLoad('F_a') will result in the transfer load on the shaft holding the pulley  
 
    PD:           [True/False] when set to true: more details will be printed 
    Eq_output:    [True/False] when set to true: the symbolic expression, and not the value, will be returned 
 
    Input/Output: 
        F_a:        [N] radial load on the axle holding the pulley
        F_t:        [N] effective tangential force to be transfered
        m:          [] belt force ratio, as in equation 16-3
        beta_1:     [°] Circumferential  angle of the belt of the small disk 
     
    """   
    
    ### start of code 
 
    ##1: section to create variables to be use 
    # create a list of symbols to use 
        # in order to have the "X" as the variables in the function call 
        # it is needed to work with "_X" as the name of the symbol variables 
    ( _F_a, _F_t, _m, _beta_1, _pi) = \
    sp.symbols(' F_a, F_t, m, beta_1, pi') 
    # create a set of variables to be used when using sympify 
    varset ={'F_a':_F_a,'F_t':_F_t,'m':_m,'beta_1':_beta_1,'pi':_pi}
    # create a list, such that symbols will be replaced with values 
    values = { _F_a:F_a, _F_t:F_t, _m:m, _beta_1:beta_1, _pi:np.pi}


    ##2: section holding the expressions and definitions, including helpers 
# replace all YY, XXX, etc by meaningfull variablenames
# as a default the first variable of the list is used 
 
    F_a_formula =  'F_t *  sqrt( m**2 + 1 -2 * m * cos( beta_1 / 180 * pi ) ) / ( m - 1 ) '
    Exp_F_a= sp.sympify( F_a_formula, locals = varset)
    Eq_F_a = sp.Eq( _F_a , Exp_F_a)

    ##3: section reordering the expressions 
    Eq2use = Eq_F_a
    # create an expression to evaluate, reordering the equation
    solution = sp.solve(Eq2use,sp.symbols(V2Calc))
    if len(solution) > 1: print("!!!!! solving for " +V2Calc+ " has multiple solutions !!!!!!")
    Exp_result = solution[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)
    # evaluate the expression and convert to standard float
    if Eq_output == False:
        Val_result = float(Exp_result.evalf(subs=values))
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)

    ##4: section to print details 
    # only print warnings when returning values
    if Eq_output==False:
        if PD:
            sp.pprint('requested value:  '+V2Calc+'= {0:.3e}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))

    ##5 retrun the proper result
    if Eq_output:
        return Eq_result
    else:
        return Val_result
# testOut = E_16_6_AxleLoad('F_a',PD=True,Eq_output=True, F_a= 1, F_t= 1, m= 1, beta_1= 150)
# sp.pprint(testOut)

def E_16_7_TotalAxleLoad(V2Calc,PD=False,Eq_output=False, F_ao=1, F_a=1, F_c=1): 
    """
    expression 16.7: total axle load, including centrifugal load 
    book R&M 6th edition 
 
    V2Calc: should be a string value, expressing which parameter is the output 
    e.g.: E_16_7_TotalAxleLoad('F_ao') will return the total axle load  
 
    PD:           [True/False] when set to true: more details will be printed 
    Eq_output:    [True/False] when set to true: the symbolic expression, and not the value, will be returned 
 
    Input/Output: 
        F_ao:       [N] total axle load
        F_a:        [N] axle load due to transmission of power
        F_c:        [N] axle load due to additional centrifugal load on belt
     
    """   
 
    ### start of code 
 
    ##1: section to create variables to be use 
    # create a list of symbols to use 
        # in order to have the "X" as the variables in the function call 
        # it is needed to work with "_X" as the name of the symbol variables 
    ( _F_ao, _F_a, _F_c) = \
    sp.symbols(' F_ao, F_a, F_t') 
    # create a set of variables to be used when using sympify 
    varset ={'F_ao':_F_ao,'F_a':_F_a,'F_c':_F_c}
    # create a list, such that symbols will be replaced with values 
    values = { _F_ao:F_ao, _F_a:F_a, _F_c:F_c}


    ##2: section holding the expressions and definitions, including helpers 
 
    F_ao_formula =  'F_a + F_c'
    Exp_F_ao= sp.sympify( F_ao_formula, locals = varset)
    Eq_F_ao = sp.Eq( _F_ao , Exp_F_ao)

    ##3: section reordering the expressions 
    Eq2use = Eq_F_ao
    # create an expression to evaluate, reordering the equation
    Exp_result = sp.solve(Eq2use,sp.symbols(V2Calc))[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)
    # evaluate the expression and convert to standard float
    if Eq_output == False:
        Val_result = float(Exp_result.evalf(subs=values))
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)

    ##4: section to print details 
    # only print warnings when returning values
    if Eq_output==False:
        if PD:
            sp.pprint('requested value:  '+V2Calc+'= {0:.3e}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))

    ##5 retrun the proper result
    if Eq_output:
        return Eq_result
    else:
        return Val_result
# testOut = E_16_7_TotalAxleLoad('F_ao',PD=True,Eq_output=True, F_ao=1  , F_a=1  , F_c= 1 )
# sp.pprint(testOut)

def E_16_8_BeltSlip(V2Calc,PD=False,Eq_output=False, psi=0.9, v_1=1, v_2=1): 
    """
    expression 16.8: calculate the belt slip 
    book R&M 6th edition 
 
    V2Calc: should be a string value, expressing which parameter is the output 
    e.g.: E_16_8_beltSlip('psi') will XXXXXXX  
 
    PD:           [True/False] when set to true: more details will be printed 
    Eq_output:    [True/False] when set to true: the symbolic expression, and not the value, will be returned 
 
    Input/Output: 
        psi:        [%] belt slip
        v_1:        [m/s] belt speed @pulley 1 (v_1 = d_1 * pi *n_1)
        v_2:        [m/s] belt speed @pulley 2 (v_1 = d_2 * pi *n_2)
     
    """   
 
    ### start of code 
 
    ##1: section to create variables to be use 
    # create a list of symbols to use 
        # in order to have the "X" as the variables in the function call 
        # it is needed to work with "_X" as the name of the symbol variables 
    ( _psi, _v_1, _v_2) = \
    sp.symbols(' psi, v_1, v_2') 
    # create a set of variables to be used when using sympify 
    varset ={'psi':_psi,'v_1':_v_1,'v_2':_v_2}
    # create a list, such that symbols will be replaced with values 
    values = { _psi:psi, _v_1:v_1, _v_2:v_2}


    ##2: section holding the expressions and definitions, including helpers 
 
 
    psi_formula =  '100 * ( v_1 - v_2 ) / v_2'
    Exp_psi= sp.sympify( psi_formula, locals = varset)
    Eq_psi = sp.Eq( _psi , Exp_psi)

    ##3: section reordering the expressions 
    Eq2use = Eq_psi
    # create an expression to evaluate, reordering the equation
    Exp_result = sp.solve(Eq2use,sp.symbols(V2Calc))[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)
    # evaluate the expression and convert to standard float
    if Eq_output == False:
        Val_result = float(Exp_result.evalf(subs=values))
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)

    ##4: section to print details 
    # only print warnings when returning values
    if Eq_output==False:
        if PD:
            sp.pprint('requested value:  '+V2Calc+'= {0:.3e}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))

    ##5 retrun the proper result
    if Eq_output:
        return Eq_result
    else:
        return Val_result
# testOut = E_16_8_BeltSlip('psi',PD=True,Eq_output=True, psi= 1 , v_1= 1 , v_2=2  )
# sp.pprint(testOut)

def E_16_9_TransmissionRatio(V2Calc,PD=False,Eq_output=False, i=1, d_1=1, d_2=1, t=0, psi=0): 
    """
    expression 16.9: transmission ratio of the belt transmission 
    book R&M 6th edition 
 
    V2Calc: should be a string value, expressing which parameter is the output 
    e.g.: E_16_9_GearRatio('i') will result in the transmission ratio of te belt transmission  
 
    PD:           [True/False] when set to true: more details will be printed 
    Eq_output:    [True/False] when set to true: the symbolic expression, and not the value, will be returned 
 
    Input/Output: 
        i:        [] transmission ratio (equivalent to gear ratio in case of gears)
        d_1:      [m] diameter pulling disk
        d_2:      [m] diameter pulled disk
        t:        [mm] belt thickness 
        psi:      [%] belt slip 
     
    """   
 
    ### start of code 
 
    ##1: section to create variables to be use 
    # create a list of symbols to use 
        # in order to have the "X" as the variables in the function call 
        # it is needed to work with "_X" as the name of the symbol variables 
    ( _i, _d_1, _d_2, _t, _psi) = \
    sp.symbols(' i, d_1, d_2, t, psi') 
    # create a set of variables to be used when using sympify 
    varset ={'i':_i,'d_1':_d_1,'d_2':_d_2,'t':_t,'psi':_psi}
    # create a list, such that symbols will be replaced with values 
    values = { _i:i, _d_1:d_1, _d_2:d_2, _t:t, _psi:psi}


    ##2: section holding the expressions and definitions, including helpers 
# replace all YY, XXX, etc by meaningfull variablenames
# as a default the first variable of the list is used 
 
    i_formula =  '( d_2 + 1E-3 * t ) / (d_1 + 1E-3 * t ) * 100 / ( 100 - psi )'
    Exp_i= sp.sympify( i_formula, locals = varset)
    Eq_i = sp.Eq( _i , Exp_i)

    ##3: section reordering the expressions 
    Eq2use = Eq_i
    # create an expression to evaluate, reordering the equation
    # first solve and double checkt the lengt of the solution
    solution = sp.solve(Eq2use,sp.symbols(V2Calc))
    if len(solution) > 1: print("!!!!! solving for " +V2Calc+ " has multiple solutions !!!!!!")
    Exp_result = solution[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)
    # evaluate the expression and convert to standard float
    if Eq_output == False:
        Val_result = float(Exp_result.evalf(subs=values))
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)

    ##4: section to print details 
    # only print warnings when returning values
    if Eq_output==False:
        if PD:
            sp.pprint('requested value:  '+V2Calc+'= {0:.3e}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))

    ##5 retrun the proper result
    if Eq_output:
        return Eq_result
    else:
        return Val_result
# testOut = E_16_9_TransmissionRatio('i',PD=True,Eq_output=True, i= 1 , d_1=1  , d_2=2  , t=1  , psi=10  )
# sp.pprint(testOut)

def E_16_10_TransmissionRatioApprox(V2Calc,PD=False,Eq_output=False, i=1, d_1=1, d_2=1): 
    """
    expression 16.10: approximate transmission ratio of belt transmission 
    book R&M 6th edition 
 
    V2Calc: should be a string value, expressing which parameter is the output 
    e.g.: E_16_10_TransmissionRatioAprox('i') will return the approximate transmission ratio of belt transmission  
 
    PD:           [True/False] when set to true: more details will be printed 
    Eq_output:    [True/False] when set to true: the symbolic expression, and not the value, will be returned 
 
    Input/Output: 
        i:          [] approximate transmission ratio
        d_1:        [m] diameter of pulling disk
        d_2:        [m] dimater of pulled disk
     
    """   
 
    ### start of code 
 
    ##1: section to create variables to be use 
    # create a list of symbols to use 
        # in order to have the "X" as the variables in the function call 
        # it is needed to work with "_X" as the name of the symbol variables 
    ( _i, _d_1, _d_2) = \
    sp.symbols(' i, d_1, d_2') 
    # create a set of variables to be used when using sympify 
    varset ={'i':_i,'d_1':_d_1,'d_2':_d_2}
    # create a list, such that symbols will be replaced with values 
    values = { _i:i, _d_1:d_1, _d_2:d_2}


    ##2: section holding the expressions and definitions, including helpers 
# replace all YY, XXX, etc by meaningfull variablenames
# as a default the first variable of the list is used 
 
    i_formula =  'd_2 / d_1'
    Exp_i= sp.sympify( i_formula, locals = varset)
    Eq_i = sp.Eq( _i , Exp_i)

    ##3: section reordering the expressions 
    Eq2use = Eq_i
    # create an expression to evaluate, reordering the equation
    # first solve and double checkt the lengt of the solution
    solution = sp.solve(Eq2use,sp.symbols(V2Calc))
    if len(solution) > 1: print("!!!!! solving for " +V2Calc+ " has multiple solutions !!!!!!")
    Exp_result = solution[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)
    # evaluate the expression and convert to standard float
    if Eq_output == False:
        Val_result = float(Exp_result.evalf(subs=values))
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)

    ##4: section to print details 
    # only print warnings when returning values
    if Eq_output==False:
        if PD:
            sp.pprint('requested value:  '+V2Calc+'= {0:.3e}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))

    ##5 retrun the proper result
    if Eq_output:
        return Eq_result
    else:
        return Val_result
# testOut = E_16_10_TransmissionRatioApprox('i',PD=True,Eq_output=True, i= 1 , d_1=1  , d_2=1  )
# sp.pprint(testOut)

def E_16_11_TensionStress(V2Calc,PD=False,Eq_output=False, sigma_1=1, F_t=1, A_S=1, m=1): 
    """
    expression 16.11: pure tension stress in the pulling section  of the belt 
    book R&M 6th edition 
 
    V2Calc: should be a string value, expressing which parameter is the output 
    e.g.: E_16_11_TensionStress('sigma_1') will result in the pure tension stress in the pulling section  of the belt  
 
    PD:           [True/False] when set to true: more details will be printed 
    Eq_output:    [True/False] when set to true: the symbolic expression, and not the value, will be returned 
 
    Input/Output: 
        sigma_1     [N/mm²] tension stress in the belt
        F_t:        [N] Equivalent cicumfrence force ()
        A_S:        [mm²]  
        m:          [] belt force ratio, equation 16.3
     
    """   
 
    ### start of code 
 
    ##1: section to create variables to be use 
    # create a list of symbols to use 
        # in order to have the "X" as the variables in the function call 
        # it is needed to work with "_X" as the name of the symbol variables 
    ( _sigma_1, _F_t, _A_S, _m) = \
    sp.symbols(' sigma_1, F_t, A_S, m') 
    # create a set of variables to be used when using sympify 
    varset ={'sigma_1':_sigma_1,'F_t':_F_t,'A_S':_A_S,'m':_m}
    # create a list, such that symbols will be replaced with values 
    values = { _sigma_1:sigma_1, _F_t:F_t, _A_S:A_S, _m:m}


    ##2: section holding the expressions and definitions, including helpers 
 
    sigma_1_formula =  'F_t / ( ( m - 1) / m * A_S) '
    Exp_sigma_1= sp.sympify( sigma_1_formula, locals = varset)
    Eq_sigma_1 = sp.Eq( _sigma_1 , Exp_sigma_1)

    ##3: section reordering the expressions 
    Eq2use = Eq_sigma_1
    # create an expression to evaluate, reordering the equation
    # first solve and double checkt the lengt of the solution
    solution = sp.solve(Eq2use,sp.symbols(V2Calc))
    if len(solution) > 1: print("!!!!! solving for " +V2Calc+ " has multiple solutions !!!!!!")
    Exp_result = solution[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)
    # evaluate the expression and convert to standard float
    if Eq_output == False:
        Val_result = float(Exp_result.evalf(subs=values))
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)

    ##4: section to print details 
    # only print warnings when returning values
    if Eq_output==False:
        if PD:
            sp.pprint('requested value:  '+V2Calc+'= {0:.3e}'.format( Val_result))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))

    ##5 retrun the proper result
    if Eq_output:
        return Eq_result
    else:
        return Val_result
# testOut = E_16_11_TensionStress('sigma_1',PD=True,Eq_output=True, sigma_1=1  , F_t=1  , A_S=1  , m=1  )
# sp.pprint(testOut)



    
def E_12_1_KeyPressure(V2Calc,PD=False,Eq_output=False,S=1,T=1,d=1,K_A=1,K_lambda=1,n=1,phi=0,h=1,h__1=0,l__1=1,p_max=1):
    """ 
    expression 12.1 Calculate the surface pressure when using a key
    book R&M 6th edition
    
    V2Calc: should be a string value, expressing which parameter is the output
    e.g. F_12_1_KeyPressure('S') would output a safety factor
    
    PD:           [True/False] when set to true more details will be print
    Eq_output:    [True/false] when set to true the symbolic, and not the value, will be returned
    
    Input/ouput:
        S:        [] veiligheidsfactor
        T:        [Nm] over te brengen nominaal torsiemoment
        d:        [mm] diameter van de as
        K_A:      [] bedrijfsfactor {tabel 3.5}
        K_lambda  [] lastverdelingsfactor 
                  methode B: {tabel 12-2c}
                  methode C: K_lambda = 1
        n:        [] aantal spieën 
        phi:      draagfactor om rekening te houden met het ongelijkmatige dragen
                  bij gebruik van meerdere spieën
                  n=1 -> phi=1; n=2 -> phi=0.75
                  Indien phi=0 wordt dit bepaald in de code
        h__1      [mm] {tabel 12-2} h__1 = h'
                  indien h__1 == 0 gegeven is wordt h__1 = 0.45*h met h dragende spiehoogte uit {tabel 12-2}
        h         [mm] {tabel 12-2} zie ook h__1
        l__1      [mm] dragende lengte van de spie: l__1 = l'
                  methode C: l__1 <= 1.3d
        p_max     [N/mm²] toelaatbare vlaktedruk R = R_e of R_m {tabel 1-4}
                  methode B: f_S.f_H.R/S  met  f_S: {tabel 12-1} & f_H: {tabel 12-2d}
                  methode C: R/S met S= S_V pf S_B uit tabel {12.1}

         
    """
    
    # TODO
    # lambdify for speedy calculations
        # this can be done using de 'lambdify(equation)'       
    # investigate subs behavior when calling within subs: 
        # it is possible to substitute without defining the symbols first
        # one can also substitute values as such:
            # S = 5
            # equation = equation.subs({'S':S})
        # this eliminates the need to create a variable with name "S" as a sp.symbol  
        # this approach should be used when using the expression, not the values, as output
    # creating the symbols, varset and values automatically 
        # this was investigated but deemed to increase complexity to much, 
        # reducing readability
    
    
    
    ### start of the code ###
    
    ##1 section to create variables to be use
    # create a list of symbols to use
        # in order to have the "X" as the variables in the function call
        # it is needed to work with "_X" as the name of the symbol variables
    
    (_S, _T, _d, _K_A, _K_lambda, _n, _psi, _h__1, _h, _l__1, _p_max) = \
    sp.symbols ('S, T, d, K_A, K_lambda, n, phi, h__1, h, l__1, p_max')
    
    # create a set of variables to be used when using sympify
    varset ={
        'S' : _S,
        'T' : _T,
        'd' : _d,
        'K_A' : _K_A,
        'K_lambda':_K_lambda,
        'n' : _n,
        'phi': _psi,
        'h__1' : _h__1,
        'h' : _h,
        'l__1' : _l__1,
        'p_max' : _p_max
        } 
    
    # create a list, such that symbols will be replaced with values
    values = {_S : S,
              _T : T,
              _d : d,
              _K_A : K_A,
              _K_lambda : K_lambda,
              _n : n,
              _psi : phi,
              _h__1 : h__1,
              _h : h,
              _l__1 : l__1,
              _p_max : p_max
              }
    
    
    ##2 section holding the expressions and definitions, including helpers
    
    # main expression 
    pressure_formula = ' ( 2 * K_A * T * K_lambda ) / ( 1E-3 * d * h__1 * l__1 * n * phi ) '
    Exp_pressure = sp.sympify(pressure_formula, locals = varset)
    # create expression for max pressure
    max_pressure = ' p_max '
    Exp_max_pressure  =sp.sympify(max_pressure, locals = varset)   
    # create an expression for the safety factor
    Eq_S = sp.Eq(_S,Exp_max_pressure/Exp_pressure)
   
    # add helper calculations  
     
    # helper 1: check if 'h' or 'h__1' is given as input, set val of h__1 if needed
    if h__1 == 0: 
        h__1 = sp.sympify( 'h * 0.45', locals = varset)
        # update the values dictionary
        update_dic = {sp.symbols('h__1') : h__1}
        values.update(update_dic)
    # helper 2: calculate phi if needed
    if phi ==0: 
        phi = 0.75 if n > 1 else 1
        update_dic = {sp.symbols('phi') : phi}
        values.update(update_dic)
    

    ##3 section reordering the expressions   
    Eq2use = Eq_S
    # create an expression to evaluate, reordering the equation
    Exp_result = sp.solve(Eq2use,sp.symbols(V2Calc))[0]
    Eq_result = sp.Eq(sp.symbols(V2Calc),Exp_result)     
    # evaluate the expression and convert to standard float
    if Eq_output == False: 
        Val_result = float(Exp_result.evalf(subs=values)) 
        # update the values dictionary
        update_dic = {sp.symbols(V2Calc) : Val_result}
        values.update(update_dic)



    ##4 Section on printing details and returning actual result
    Print2debug = False
    if Print2debug:
        print('requested value:  '+V2Calc+'= {0:.2f}'.format( Val_result))
        sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))  
    
    # only print warnings when returning values
    if Eq_output==False:    
        # calculate the value of S
        if V2Calc != 'S':
            S = float(sp.solve(Eq_S,sp.symbols('S'))[0].evalf(subs=values))
        else:
            S = Val_result
        #always print warnings, even when PD = False
        if S <= 1:
            print('!!! safety factor key pressure below or equal to 1: S = {0:.3f} !!!'.format(S))
        # check on l__1 <= 1.3(d)
        if V2Calc == 'l__1': l__1 = Val_result  # in case l__1 is calculated we need to update
        if l__1 > 1.3*d:        
            print('!!! if method C is used: l__1 <= 1.3(d) <->  {0:3f} > 1.3({1:3f})  !!!'.format(l__1,d))
        # if detailed printing is required
        if PD or S <1: 
            print('requested value:  '+V2Calc+'= {0:.2f}'.format( Val_result))
            # sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))
            if S > 1:
                print('safety factor key pressure is above 1: S = {0:.3f}'.format(S))
            else: 
                print('!!! safety factor key pressure below or equal to 1: S = {0:.3f} !!!'.format(S))
    else:
        if PD:
            sp.pprint((sp.Eq(sp.sympify(V2Calc + ' ' ,locals = varset) ,Exp_result)))  
        
    ##5 retrun the proper result
    if Eq_output:
        return Eq_result
    else:
        return Val_result  
# testOut=E_12_1_KeyPressure('l__1',PD=True,Eq_output=True,p_max = 1000, S = 5, d= 2, T = 20)

# # get a list of symbols out of the output
# h = testOut.atoms(sp.Symbol)
# # create new variables, ASSUMPTION: sympy is imported as sp
# for val in h:
#     exec(val.name + " = sp.symbols('" + val.name + "')")
#     print('created a symbol with name ' + val.name)

        
        
    
    
    
    
    
