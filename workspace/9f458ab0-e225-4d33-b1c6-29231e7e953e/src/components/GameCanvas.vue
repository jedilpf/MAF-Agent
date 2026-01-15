<template>
  <canvas ref="canvas" @keydown="handleKeydown" tabindex="0"></canvas>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch } from 'vue'
import { useGameStore } from '@/stores/game'
import { Direction } from '@/types'
import { KEYBOARD_MAPPING } from '@/core/constants'

const gameStore = useGameStore()
const canvas = ref<HTMLCanvasElement | null>(null)
let gameLoop: number | null = null

const drawGame = () => {
  if (!canvas.value) return

  const ctx = canvas.value.getContext('2d')
  if (!ctx) return

  const { gridSize, gridWidth, gridHeight, snake, food } = gameStore.state

  // 清空画布
  ctx.clearRect(0, 0, canvas.value.width, canvas.value.height)

  // 绘制蛇
  snake.forEach((segment, index) => {
    ctx.fillStyle = index === 0 ? '#42b983' : '#359469'
    ctx.fillRect(segment.x * gridSize, segment.y * gridSize, gridSize - 1, gridSize - 1)
  })

  // 绘制食物
  ctx.fillStyle = '#ff4444'
  ctx.fillRect(food.x * gridSize, food.y * gridSize, gridSize - 1, gridSize - 1)
}

const handleKeydown = (event: KeyboardEvent) => {
  event.preventDefault()
  const direction = KEYBOARD_MAPPING[event.code]
  if (direction) {
    gameStore.changeDirection(direction as Direction)
  }
}

const startGameLoop = () => {
  if (gameLoop) return

  let lastTime = 0
  const loop = (timestamp: number) => {
    if (!lastTime) lastTime = timestamp
    const delta = timestamp - lastTime

    if (delta >= gameStore.state.speed && gameStore.isPlaying) {
      gameStore.gameStep()
      drawGame()
      lastTime = timestamp
    }

    gameLoop = requestAnimationFrame(loop)
  }

  gameLoop = requestAnimationFrame(loop)
}

const stopGameLoop = () => {
  if (gameLoop) {
    cancelAnimationFrame(gameLoop)
    gameLoop = null
  }
}

onMounted(() => {
  if (canvas.value) {
    const { gridSize, gridWidth, gridHeight } = gameStore.state
    canvas.value.width = gridWidth * gridSize
    canvas.value.height = gridHeight * gridSize
  }

  drawGame()
  startGameLoop()

  // 监听游戏状态变化
  watch(() => gameStore.state.gameStatus, () => {
    drawGame()
  })

  // 监听游戏速度变化
  watch(() => gameStore.state.speed, () => {
    stopGameLoop()
    startGameLoop()
  })
})

onUnmounted(() => {
  stopGameLoop()
})
</script>

<style scoped>
canvas {
  border: 2px solid #333;
  border-radius: 4px;
  background-color: #f5f5f5;
}
</style>
