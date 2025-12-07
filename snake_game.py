SNAKE_GAME_HTML = """
<!DOCTYPE html>
<html lang=\"sk\">
  <head>
    <meta charset=\"UTF-8\" />
    <title>Hadík</title>
    <style>
      body {
        margin: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        background: #0b1726;
        color: #f2f5f9;
        font-family: Arial, sans-serif;
      }

      .container {
        text-align: center;
      }

      #game {
        background: #111c30;
        border: 2px solid #3dd68c;
      }

      .stats {
        margin-top: 12px;
        font-size: 16px;
      }

      .controls {
        margin-top: 8px;
        color: #9fb3c8;
        font-size: 14px;
      }
    </style>
  </head>
  <body>
    <div class=\"container\">
      <canvas id=\"game\" width=\"400\" height=\"400\"></canvas>
      <div class=\"stats\">Skóre: <span id=\"score\">0</span></div>
      <div class=\"controls\">Ovládanie: šípky alebo W/A/S/D, R pre reset</div>
    </div>
    <script>
      const canvas = document.getElementById("game");
      const ctx = canvas.getContext("2d");
      const tileSize = 20;
      const tiles = canvas.width / tileSize;

      let direction = { x: 1, y: 0 };
      let pendingDirection = direction;
      let snake;
      let food;
      let score;
      let intervalId;
      const speedMs = 120;

      function resetGame() {
        snake = [
          { x: 8, y: 10 },
          { x: 7, y: 10 },
          { x: 6, y: 10 },
        ];
        direction = { x: 1, y: 0 };
        pendingDirection = direction;
        food = spawnFood();
        score = 0;
        document.getElementById("score").textContent = score;
        if (intervalId) clearInterval(intervalId);
        intervalId = setInterval(step, speedMs);
      }

      function spawnFood() {
        let newFood;
        do {
          newFood = {
            x: Math.floor(Math.random() * tiles),
            y: Math.floor(Math.random() * tiles),
          };
        } while (snake.some((segment) => segment.x === newFood.x && segment.y === newFood.y));
        return newFood;
      }

      function step() {
        direction = pendingDirection;
        const head = {
          x: snake[0].x + direction.x,
          y: snake[0].y + direction.y,
        };

        if (
          head.x < 0 ||
          head.x >= tiles ||
          head.y < 0 ||
          head.y >= tiles ||
          snake.some((segment) => segment.x === head.x && segment.y === head.y)
        ) {
          resetGame();
          return;
        }

        snake.unshift(head);

        if (head.x === food.x && head.y === food.y) {
          score += 10;
          document.getElementById("score").textContent = score;
          food = spawnFood();
        } else {
          snake.pop();
        }

        draw();
      }

      function drawGrid() {
        ctx.strokeStyle = "#1e2a3d";
        for (let i = 0; i <= tiles; i++) {
          ctx.beginPath();
          ctx.moveTo(i * tileSize, 0);
          ctx.lineTo(i * tileSize, canvas.height);
          ctx.stroke();
          ctx.beginPath();
          ctx.moveTo(0, i * tileSize);
          ctx.lineTo(canvas.width, i * tileSize);
          ctx.stroke();
        }
      }

      function draw() {
        ctx.fillStyle = "#0b1726";
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        drawGrid();

        ctx.fillStyle = "#3dd68c";
        snake.forEach((segment, index) => {
          ctx.fillRect(
            segment.x * tileSize + 2,
            segment.y * tileSize + 2,
            tileSize - 4,
            tileSize - 4
          );
          if (index === 0) {
            ctx.fillStyle = "#32b76c";
            ctx.fillRect(
              segment.x * tileSize + 2,
              segment.y * tileSize + 2,
              tileSize - 4,
              tileSize - 4
            );
            ctx.fillStyle = "#3dd68c";
          }
        });

        ctx.fillStyle = "#f2a516";
        ctx.fillRect(
          food.x * tileSize + 4,
          food.y * tileSize + 4,
          tileSize - 8,
          tileSize - 8
        );
      }

      const directionMap = {
        ArrowUp: { x: 0, y: -1 },
        ArrowDown: { x: 0, y: 1 },
        ArrowLeft: { x: -1, y: 0 },
        ArrowRight: { x: 1, y: 0 },
        w: { x: 0, y: -1 },
        s: { x: 0, y: 1 },
        a: { x: -1, y: 0 },
        d: { x: 1, y: 0 },
      };

      window.addEventListener("keydown", (event) => {
        if (event.key.toLowerCase() === "r") {
          resetGame();
          return;
        }

        const nextDirection = directionMap[event.key];
        if (!nextDirection) return;

        const isOpposite =
          direction.x + nextDirection.x === 0 &&
          direction.y + nextDirection.y === 0;

        if (!isOpposite) {
          pendingDirection = nextDirection;
        }
      });

      resetGame();
    </script>
  </body>
</html>
"""
