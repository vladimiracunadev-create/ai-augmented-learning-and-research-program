// El buscador trata cada palabra como prefijo: sin esto, «de» coincide con
// «defensa», «destructiva»... y tapa los resultados de verdad.
(() => {
  const vacias = new Set(("a al con de del el en es la las lo los o para por que se sin su un una y").split(" "));
  const enviar = Worker.prototype.postMessage;
  Worker.prototype.postMessage = function (mensaje, ...resto) {
    if (mensaje && mensaje.type === 2 && typeof mensaje.data === "string") {
      const utiles = mensaje.data.split(/\s+/).filter(p => p && !vacias.has(p.toLowerCase().replace(/\*+$/, "")));
      if (utiles.length) mensaje = { ...mensaje, data: utiles.join(" ") };
    }
    return enviar.call(this, mensaje, ...resto);
  };
})();
