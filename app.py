import streamlit as st
import math
st.set_page_config(page_title="DP Flow Converter")
st.title("DP Flow Converter")
DP_max = st.number_input("DP Max en mbar", value=500.0)
K = st.number_input("K-factor", value=120.0)
def dp_vers_ma(dp):
    debit = K * math.sqrt(max(dp, 0))
    pourcent = dp / DP_max * 100
    ma = 4 + pourcent * 16 / 100
    return debit, pourcent, ma
def ma_vers_dp(ma):
    pourcent = (ma - 4) / 16 * 100
    dp = pourcent / 100 * DP_max
    debit = K * math.sqrt(max(dp, 0))
    return dp, debit, pourcent
mode = st.selectbox("Choisis le mode", ["1 - DP vers Débit et mA", "2 - mA vers DP et Débit", "3 - Test complet de boucle"])
if mode.startswith("1"):
    dp = st.number_input("DP mesuré en mbar", value=125.0)
    if st.button("Calculer"):
        debit, pourcent, ma = dp_vers_ma(dp)
        st.success("Résultat")
        st.write(f"DP : {dp:.1f} mbar")
        st.write(f"Débit : {debit:.1f} m3/h")
        st.write(f"Courant : {ma:.2f} mA")
elif mode.startswith("2"):
    ma = st.number_input("mA lu au DCS", value=12.0)
    if st.button("Calculer"):
        dp, debit, pourcent = ma_vers_dp(ma)
        st.success("Résultat")
        st.write(f"DP attendu : {dp:.1f} mbar")
        st.write(f"Débit : {debit:.1f} m3/h")
else:
    ma_4 = st.number_input("Lu DCS pour 4 mA", value=4.0)
    ma_8 = st.number_input("Lu DCS pour 8 mA", value=8.0)
    ma_12 = st.number_input("Lu DCS pour 12 mA", value=12.0)
    ma_16 = st.number_input("Lu DCS pour 16 mA", value=16.0)
    ma_20 = st.number_input("Lu DCS pour 20 mA", value=20.0)
    if st.button("Lancer le test"):
        pts = [(4,ma_4),(8,ma_8),(12,ma_12),(16,ma_16),(20,ma_20)]
        max_ec = 0
        for ref, lu in pts:
            dp, debit, pourcent = ma_vers_dp(lu)
            ec = lu - ref
            max_ec = max(max_ec, abs(ec))
            st.write(f"{ref} mA -> Lu {lu:.2f} mA | Ecart {ec:+.2f} | DP {dp:.1f} mbar | Débit {debit:.1f}")
        if max_ec <= 0.08:
            st.success(f"BOUCLE BONNE, écart max {max_ec:.2f} mA")
        elif max_ec <= 0.20:
            st.warning(f"A SURVEILLER, écart max {max_ec:.2f} mA")
        else:
            st.error(f"BOUCLE A RECALIBRER, écart max {max_ec:.2f} mA")
