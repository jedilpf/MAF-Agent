/**
 * 游戏状态管理仓库 (Pinia Store)
 * 作为整个游戏状态的单一事实来源，管理所有响应式状态和核心业务逻辑。
 */
import { defineStore } from 'pinia';
import { reactive, computed } from 'vue';
import { GameState, GameStatus, Direction } from '@/types';
import {
  INITIAL_STATE,
  STORAGE_KEYS,
  SPEED_RULES,
} from '@/core/constants';
import { moveSnake, checkSelfCollision, checkWallCollision, resetSnake } from '@/core/snake';
import { generateFood } from '@/core/food';

export const useGameStore = defineStore('game', () => {
  // --- 响应式状态 ---
  const state = reactive<GameState>({
    ...INITIAL_STATE,
    // 从本地存储初始化最高分
    highScore: Number(localStorage.getItem(STORAGE_KEYS.HIGH_SCORE)) || 0,
  });

  // --- 计算属性 (Getters) ---
  const isPlaying = computed(() => state.gameStatus === GameStatus.PLAYING);
  const isPaused = computed(() => state.gameStatus === GameStatus.PAUSED);
  const isGameOver = computed(() => state.gameStatus === GameStatus.GAME_OVER);

  // --- 动作 (Actions) ---
  /**
   * 开始新游戏
   * 重置所有状态（除了最高分），并生成第一个食物。
   */
  function startGame() {
    Object.assign(state, {
      ...INITIAL_STATE,
      highScore: state.highScore, // 保留最高分
      gameStatus: GameStatus.PLAYING,
    });
    state.snake = resetSnake();
    state.food = generateFood(state.snake, state.gridWidth, state.gridHeight);
  }

  /**
   * 暂停或继续游戏
   */
  function togglePause() {
    if (state.gameStatus === GameStatus.PLAYING) {
      state.gameStatus = GameStatus.PAUSED;
    } else if (state.gameStatus === GameStatus.PAUSED) {
      state.gameStatus = GameStatus.PLAYING;
    }
    // 其他状态（IDLE, GAME_OVER）下按暂停键无反应
  }

  /**
   * 更新移动方向（带缓冲）
   * 确保不会在一帧内直接反向，防止“自杀”。
   * @param newDirection 新的方向
   */
  function changeDirection(newDirection: Direction) {
    // 防止180度直接反向
    const isOpposite =
      (newDirection === Direction.UP && state.direction === Direction.DOWN) ||
      (newDirection === Direction.DOWN && state.direction === Direction.UP) ||
      (newDirection === Direction.LEFT && state.direction === Direction.RIGHT) ||
      (newDirection === Direction.RIGHT && state.direction === Direction.LEFT);

    if (!isOpposite) {
      state.nextDirection = newDirection;
    }
  }

  /**
   * 游戏主循环的一步更新
   * 由 useGameLoop 调用，负责移动、碰撞检测、分数更新等。
   */
  function gameStep() {
    // 1. 应用缓冲的方向
    state.direction = state.nextDirection;

    // 2. 移动蛇，并判断是否吃到食物
    const { newSnake, hasEaten } = moveSnake(
      state.snake,
      state.direction,
      state.food,
      state.gridWidth,
      state.gridHeight
    );
    state.snake = newSnake;

    // 3. 碰撞检测
    const head = state.snake[0];
    if (checkWallCollision(head, state.gridWidth, state.gridHeight) || checkSelfCollision(state.snake)) {
      endGame();
      return; // 游戏结束，不再处理食物和分数
    }

    // 4. 处理吃到食物的情况
    if (hasEaten) {
      // 增加分数
      state.score += 1;
      // 更新最高分
      if (state.score > state.highScore) {
        state.highScore = state.score;
        localStorage.setItem(STORAGE_KEYS.HIGH_SCORE, state.highScore.toString());
      }
      // 生成新食物
      state.food = generateFood(state.snake, state.gridWidth, state.gridHeight);
      // 检查是否需要加速 (US-09)
      updateSpeed();
    }
  }

  /**
   * 根据当前分数更新游戏速度
   * 遵循 SPEED_RULES 中定义的规则。
   */
  function updateSpeed() {
    const { SCORE_INTERVAL, SPEED_DECREMENT, MIN_SPEED } = SPEED_RULES;
    // 计算目标速度：初始速度 - (分数/间隔) * 递减量
    const targetSpeed = INITIAL_STATE.speed - Math.floor(state.score / SCORE_INTERVAL) * SPEED_DECREMENT;
    // 速度不能低于最小值
    state.speed = Math.max(targetSpeed, MIN_SPEED);
  }

  /**
   * 结束游戏
   */
  function endGame() {
    state.gameStatus = GameStatus.GAME_OVER;
  }

  // --- 暴露给外部使用的状态和方法 ---
  return {
    // 状态
    state,
    // 计算属性
    isPlaying,
    isPaused,
    isGameOver,
    // 方法
    startGame,
    togglePause,
    changeDirection,
    gameStep,
    endGame,
  };
});
