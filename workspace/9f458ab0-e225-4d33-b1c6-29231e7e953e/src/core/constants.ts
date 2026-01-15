/**
 * 游戏常量配置
 * 集中管理所有可配置的常量，便于后续调整和平衡游戏性。
 */
import { GameState } from '@/types';

/**
 * 初始游戏状态常量
 */
export const INITIAL_STATE: Omit<GameState, 'highScore'> = {
  // 初始蛇：长度为3，水平放置在画布中部偏左
  snake: [
    { x: 5, y: 10 },
    { x: 4, y: 10 },
    { x: 3, y: 10 },
  ],
  // 初始食物位置（将在游戏开始时随机生成）
  food: { x: 0, y: 0 },
  // 初始方向向右
  direction: 'RIGHT' as const,
  nextDirection: 'RIGHT' as const,
  // 初始分数
  score: 0,
  // 游戏状态
  gameStatus: 'IDLE' as const,
  // 初始速度：每 150 毫秒移动一格
  speed: 150,
  // 网格大小：每个格子 20px * 20px
  gridSize: 20,
  // 游戏画布网格尺寸：30列 * 20行
  gridWidth: 30,
  gridHeight: 20,
};

/**
 * 本地存储键名
 */
export const STORAGE_KEYS = {
  HIGH_SCORE: 'snake_game_high_score',
} as const;

/**
 * 分数与速度的映射关系
 * 定义每得多少分，游戏速度提升一次，以及每次提升的幅度。
 * 例如：每得5分，速度减少10毫秒（即变快），最低不低于50毫秒。
 */
export const SPEED_RULES = {
  SCORE_INTERVAL: 5,      // 分数间隔
  SPEED_DECREMENT: 10,    // 每次减少的毫秒数
  MIN_SPEED: 50,          // 最低速度（最快）
} as const;

/**
 * 移动端触摸方向判定阈值
 * 滑动距离超过此像素数才被认为是一次有效的方向操作
 */
export const TOUCH_THRESHOLD = 30;

/**
 * 方向键与键盘按键的映射
 * 同时支持 WASD 和方向键，提升操作体验。
 */
export const KEYBOARD_MAPPING: Record<string, string> = {
  ArrowUp: 'UP',
  ArrowDown: 'DOWN',
  ArrowLeft: 'LEFT',
  ArrowRight: 'RIGHT',
  KeyW: 'UP',
  KeyS: 'DOWN',
  KeyA: 'LEFT',
  KeyD: 'RIGHT',
};
