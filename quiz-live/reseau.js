// ===== Réglage du relais TURN (pour que ça marche en 4G et sur le réseau du lycée) =====
// 1. Crée un compte gratuit sur https://www.metered.ca/tools/openrelay/ (20 Go/mois gratuits)
// 2. Dans le tableau de bord : TURN Server > ton appli > copie l'adresse "API" qui ressemble à
//    https://TONAPPLI.metered.live/api/v1/turn/credentials?apiKey=XXXXXXXX
// 3. Colle-la entre les guillemets ci-dessous, puis enregistre (Commit) sur GitHub.
window.TURN_URL = "";

// ===== Ne rien modifier en dessous =====
window.chargerIce = async function () {
  const base = [{ urls: "stun:stun.l.google.com:19302" }];
  if (!window.TURN_URL) return { iceServers: base, relais: false };
  try {
    const r = await fetch(window.TURN_URL);
    const s = await r.json();
    if (!Array.isArray(s) || !s.length) throw new Error("vide");
    return { iceServers: base.concat(s), relais: true };
  } catch (e) {
    return { iceServers: base, relais: false };
  }
};
