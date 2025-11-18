import CoolProp.CoolProp as CP

# --- BASIC SETTINGS ---
fluid = "R1234ze(E)"   # refrigerant you're using
p_bar = 8.0            # guess a system pressure (bar) for now
p = p_bar * 1e5        # convert bar -> Pa

print(f"Fluid: {fluid}")
print(f"Pressure: {p_bar:.2f} bar ({p:.0f} Pa)")

# --- SATURATION PROPERTIES AT THIS PRESSURE ---
T_sat = CP.PropsSI("T", "P", p, "Q", 0, fluid)   # saturation temperature (K)

h_L   = CP.PropsSI("H", "P", p, "Q", 0, fluid)   # sat. liquid enthalpy (J/kg)
rho_L = CP.PropsSI("D", "P", p, "Q", 0, fluid)   # sat. liquid density (kg/m^3)

h_V   = CP.PropsSI("H", "P", p, "Q", 1, fluid)   # sat. vapor enthalpy (J/kg)
rho_V = CP.PropsSI("D", "P", p, "Q", 1, fluid)   # sat. vapor density (kg/m^3)

print("\n--- Saturation state at this pressure ---")
print(f"T_sat        = {T_sat - 273.15:.2f} °C")
print(f"Sat liquid:  h_L  = {h_L:.1f} J/kg,  rho_L = {rho_L:.1f} kg/m^3")
print(f"Sat vapor :  h_V  = {h_V:.1f} J/kg,  rho_V = {rho_V:.3f} kg/m^3")

# --- PICK AN INLET QUALITY (MASS FRACTION VAPOR) ---
x_in = 0.30   # 30% vapor, 70% liquid for example

h_in = x_in * h_V + (1 - x_in) * h_L

print("\n--- Example inlet state ---")
print(f"Inlet quality x_in = {x_in:.2f}")
print(f"Inlet enthalpy h_in = {h_in:.1f} J/kg")

# If device is adiabatic at same pressure, outlet quality implied by h_in:
x_out = (h_in - h_L) / (h_V - h_L)

print("\n--- Implied outlet quality at same pressure (adiabatic) ---")
print(f"x_out ≈ {x_out:.3f}")
