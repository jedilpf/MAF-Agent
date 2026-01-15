<template>
  <div class="game-container">
    <h1>贪吃蛇游戏</h1>
    <div class="game-info">
      <div>分数: {{ gameStore.state.score }}</div>
      <div>最高分: {{ gameStore.state.highScore }}</div>
      <div>速度: {{ gameStore.state.speed }}ms</div>
    </div>
    <div class="game-controls">
      <button @click="startGame" :disabled="gameStore.isPlaying">开始游戏</button>
      <button @click="togglePause" :disabled="!gameStore.isPlaying && !gameStore.isPaused">
        {{ gameStore.isPaused ? '继续' : '暂停' }}
      </button>
    </div>
    <GameCanvas />
  </div>
</template>

<script setup lang="ts">
import { useGameStore } from '@/stores/game'
import GameCanvas from '@/components/GameCanvas.vue'

const gameStore = useGameStore()

const startGame = () => {
  gameStore.startGame()
}

const togglePause = () => {
  gameStore.togglePause()
}
</script>

<style scoped>
.game-container {
  text-align: center;
  padding: 20px;
  max-width: 800px;
  margin: 0 auto;
}

h1 {
  color: #333;
  margin-bottom: 20px;
}

.game-info {
  display: flex;
  justify-content: space-around;
  margin-bottom: 20px;
  font-size: 18px;
  font-weight: bold;
}

.game-controls {
  margin-bottom: 20px;
}

button {
  padding: 10px 20px;
  font-size: 16px;
  margin: 0 10px;
  cursor: pointer;
  background-color: #42b983;
  color: white;
  border: none;
  border-radius: 4px;
}

button:hover:not(:disabled) {
  background-color: #359469;
}

button:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}
</style>
