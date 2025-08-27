<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Hack da Roleta</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600&display=swap');

    body {
      font-family: 'Orbitron', sans-serif;
      background: radial-gradient(circle, #000000, #1a1a1a);
      color: #00fff7;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: flex-start;
      padding: 40px 20px;
      min-height: 100vh;
    }

    h1 {
      font-size: 2.5rem;
      margin-bottom: 10px;
      color: #ffffff;
      text-shadow: 0 0 10px #00fff7, 0 0 20px #00fff7;
    }

    input, button {
      padding: 12px 20px;
      font-size: 18px;
      margin: 10px;
      border-radius: 8px;
      border: none;
      outline: none;
      background-color: #101010;
      color: #00fff7;
      border: 2px solid #00fff7;
    }

    button:hover {
      background-color: #00fff7;
      color: #000;
      cursor: pointer;
    }

    #resultado {
      white-space: pre-wrap;
      border: 2px solid #00fff7;
      padding: 15px;
      margin-top: 20px;
      width: 100%;
      max-width: 480px;
      background: #0d0d0d;
      box-shadow: 0 0 10px #00fff7;
      border-radius: 10px;
      font-size: 0.95rem;
    }

    #coluna-status {
      margin-top: 30px;
      padding: 10px;
      border: 2px dashed #00fff7;
      max-width: 480px;
      width: 100%;
      background-color: #1a1a1a;
      border-radius: 10px;
      text-align: center;
    }
  </style>
</head>
<body>
  <h1>🤖 Hack da Roleta</h1>

  <p>Digite o número que acabou de sair:</p>
  <input type="number" id="numero" min="0" max="36">
  <button onclick="gerarSinal()">Gerar Sinal</button>

  <div id="resultado"></div>
  <div id="coluna-status"></div>

  <script>
    const historico = [];

    const colunas = {
      1: 1, 2: 2, 3: 3,
      4: 1, 5: 2, 6: 3,
      7: 1, 8: 2, 9: 3,
      10: 1, 11: 2, 12: 3,
      13: 1, 14: 2, 15: 3,
      16: 1, 17: 2, 18: 3,
      19: 1, 20: 2, 21: 3,
      22: 1, 23: 2, 24: 3,
      25: 1, 26: 2, 27: 3,
      28: 1, 29: 2, 30: 3,
      31: 1, 32: 2, 33: 3,
      34: 1, 35: 2, 36: 3
    };

    const sinais = {
      0: { entrada: "6 V do número 0 ", cobertura: "T9 / T1 / T5" },
      1: { entrada: "T1 e T3 com 1 vizinho", cobertura: "T1 / T4 / T7 / 18" },
      2: { entrada: "T4 e T6 com 1 vizinho", cobertura: "T4 / T6 / T8" },
      3: { entrada: "T5 e T7 com 1 vizinho", cobertura: "T4 / T5 / T7" },
      4: { entrada: "T2 e T5 com 1 vizinho", cobertura: "T2 / T6 / T8" },
      5: { entrada: "T5 com 2 vizinhos", cobertura: "T0 / T4 / T7" },
      6: { entrada: "T2 e T4 com 1 vizinho", cobertura: "T2 / T3 / T6 / T9" },
      7: { entrada: "T3 com 2 vizinhos", cobertura: "T5 / T6 / T7" },
      8: { entrada: "Cobrir região Tier com 6 vizinhos e zero com 3", cobertura: "T2 / T4 / T9 / T1" },
      9: { entrada: "9/19/29 com 2 vizinhos", cobertura: "T0 / T1 / T8" },
      10: { entrada: "T5 e T2 com 1 vizinho", cobertura: "T5 / T1 / T9" },
      11: { entrada: "Gêmeos 11/22/33/0 com 2 vizinhos", cobertura: "17 / 27 / 19 / 4" },
      12: { entrada: "T2 e T4 com 1 vizinho", cobertura: "12, 21, 13, 31, 23, 32" },
      13: { entrada: "T1 e T3 com 1 vizinho", cobertura: "12, 21, 13, 31, 23, 32, 33, 28" },
      14: { entrada: "T4 e T1 com 1 vizinho", cobertura: "T2 / T6 / T8" },
      15: { entrada: "T5 e T0 com 1 vizinho", cobertura: "T4 / T6 / T3" },
      16: { entrada: "T3 e T9 com 1 vizinho", cobertura: "T2 / T4 / T5" },
      17: { entrada: "0/31/13 com 2 laterais", cobertura:"T7 / T1 / T4" },
      18: { entrada: "T8 e T5 com 1 vizinho", cobertura: "T9 / T4" },
      19: { entrada: "T9 e T6 com 1 vizinho", cobertura: "T3 / T8 / T4" },
      20: { entrada: "T0 e T5 com 1 vizinho", cobertura: "T6 / T1 / T5" },
      21: { entrada: "T2 e T3 com 1 vizinho", cobertura: "12, 21, 13, 31, 23, 32" },
      22: { entrada: "Gêmeos 11/22/33/0 com 2 LATERAIS", cobertura: "27 / 17 / 19 / 4" },
      23: { entrada: "T0 e T5 com 1 vizinho", cobertura: "12, 21, 13, 31, 23, 32" },
      24: { entrada: "T4 e T1 com 1 vizinho", cobertura: "T2 / T4 / T6" },
      25: { entrada: "T5 e T0 com 1 vizinho", cobertura: "T2 / T8" },
      26: { entrada: "T6 e T3 com 1 vizinho", cobertura: "T9 / T5 / T6 / T7" },
      27: { entrada: "17 e 20 com 1 vizinho", cobertura: "T3 / T5 / 0, 31, 13" },
      28: { entrada: "14/19/24/15 com 1 vizinho", cobertura: "T8 / T1 / T9" },
      29: { entrada: "T9 e T0 com 1 vizinho", cobertura: "T0 / T6 / T3" },
      30: { entrada: "T5 e T7 com 1 vizinho", cobertura: "T1 / T5 / T9" },
      31: { entrada: "T1 e T3 com 1 vizinho", cobertura: "12, 21, 13, 31, 23, 32" },
      32: { entrada: "T1 e T3 com 1 vizinho", cobertura: "12, 21, 13, 31, 23, 32" },
      33: { entrada: "Gêmeos 11/22/33/0 com 2 vizinhos", cobertura: "17 / 27 / 19 / 4" },
      34: { entrada: "T4 e T2 com 1 vizinho", cobertura: "T2 / T6 / T8" },
      35: { entrada: "T6 e T3 com 1 vizinho", cobertura: "T3 / T6 / T7" },
      36: { entrada: "T6 e T8 com 1 vizinho", cobertura: "T3 / T6 / T9 / 2" }
    };

    function gerarSinal() {
      const numero = parseInt(document.getElementById("numero").value);
      if (isNaN(numero) || numero < 0 || numero > 36) return;

      historico.push(numero);
      if (historico.length > 15) historico.shift();

      const resultado = document.getElementById("resultado");
      const sinal = sinais[numero];

      if (sinal) {
        resultado.innerHTML = `🚘 ENTRADA CONFIRMADA 🚘<br>💎 Roleta Ao Vivo<br>➡️ Entrada: ${sinal.entrada}<br>⚠️ Cobertura: ${sinal.cobertura}<br>😀 Aguardar cair o número ${numero} para entrada<br>🔞 Opere com responsabilidade 🔞`;
      } else {
        resultado.innerHTML = `⚠️ Número ${numero} ainda sem entrada configurada.<br>Por favor, cadastre as informações.`;
      }

      // Atualiza status das colunas
      const statusColuna = document.getElementById("coluna-status");
      const ultimasColunas = historico.map(n => colunas[n]).filter(Boolean);
      const ultima = ultimasColunas[ultimasColunas.length - 1];
      const penultima = ultimasColunas[ultimasColunas.length - 2];
      const antepenultima = ultimasColunas[ultimasColunas.length - 3];

      let msgColuna = `📊 Últimas colunas: ${ultimasColunas.join(" - ")}`;
      if (ultima && penultima && antepenultima && ultima === penultima && penultima === antepenultima) {
        msgColuna += `<br>⚠️ Padrão: Mesma coluna 3x consecutivas`;
      } else if (penultima && antepenultima && penultima === antepenultima && ultima && ultima !== penultima) {
        msgColuna += `<br>✅ Quebra de padrão com sucesso!`;
      }

      statusColuna.innerHTML = msgColuna;
    }

    document.getElementById("numero").addEventListener("keypress", function(event) {
      if (event.key === "Enter") {
        gerarSinal();
      }
    });
  </script>
</body>
</html>
