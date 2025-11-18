from CoolProp.CoolProp import PropsSI

fluid = "R1234ze(E)"

# --- Vapor stream nominal state ---
P_v = 994e3                 # Pa  (994 kPa)
T_v = 58.3 + 273.15         # K   (58.3 °C)

h_v   = PropsSI("H", "P", P_v, "T", T_v, fluid)      # Enthalpy [J/kg]
rho_v = PropsSI("D", "P", P_v, "T", T_v, fluid)      # Density [kg/m^3]
mu_v  = PropsSI("V", "P", P_v, "T", T_v, fluid)      # Viscosity [Pa·s]
cp_v  = PropsSI("Cpmass", "P", P_v, "T", T_v, fluid) # Cp [J/kg/K]
k_v   = PropsSI("L", "P", P_v, "T", T_v, fluid)      # k [W/m/K]
x_v   = PropsSI("Q", "P", P_v, "T", T_v, fluid)      # Quality (0–1 if 2-phase)

print("VAPOR nominal:")
print("  h_v   =", h_v)
print("  rho_v =", rho_v)
print("  mu_v  =", mu_v)
print("  cp_v  =", cp_v)
print("  k_v   =", k_v)
print("  x_v   =", x_v)

# --- Liquid stream nominal state ---
P_l = 977e3                 # Pa  (977 kPa)
T_l = 40.1 + 273.15         # K   (40.1 °C)

h_l   = PropsSI("H", "P", P_l, "T", T_l, fluid)
rho_l = PropsSI("D", "P", P_l, "T", T_l, fluid)
mu_l  = PropsSI("V", "P", P_l, "T", T_l, fluid)
cp_l  = PropsSI("Cpmass", "P", P_l, "T", T_l, fluid)
k_l   = PropsSI("L", "P", P_l, "T", T_l, fluid)
x_l   = PropsSI("Q", "P", P_l, "T", T_l, fluid)

print("\nLIQUID nominal:")
print("  h_l   =", h_l)
print("  rho_l =", rho_l)
print("  mu_l  =", mu_l)
print("  cp_l  =", cp_l)
print("  k_l   =", k_l)
print("  x_l   =", x_l)
