/**
 * 游戏核心类型定义
 * 此文件定义了整个游戏中使用的基础数据类型和枚举，确保类型安全。
 */

/**
 * 表示游戏网格中的一个坐标点
 */
export interface Position {
  x: number;
  y: number;
}

/**
 * 蛇的移动方向枚举
 */
export enum Direction {
  UP = 'UP',
  DOWN = 'DOWN',
  LEFT = 'LEFT',
  RIGHT = 'RIGHT',
}

/**
 * 游戏状态枚举
 */
export enum GameStatus {
  IDLE = 'IDLE',      // 初始状态，未开始
  PLAYING = 'PLAYING', // 游戏中
  PAUSED = 'PAUSED',   // 暂停
  GAME_OVER = 'GAME_OVER', // 游戏结束
}

/**
 * 游戏核心状态接口
 * 这是整个游戏状态的单一事实来源
 */
export interface GameState {
  snake: Position[];          // 蛇身坐标数组，第一个元素是蛇头
  food: Position;             // 食物坐标
  direction: Direction;       // 当前移动方向
  nextDirection: Direction;   // 下一帧的移动方向（用于输入缓冲）
  score: number;              // 当前分数
  highScore: number;          // 历史最高分
  gameStatus: GameStatus;     // 游戏状态
  speed: number;              // 游戏速度（帧间隔，毫秒）
  gridSize: number;           // 网格大小（每格的像素数）
  gridWidth: number;          // 画布宽度（格子数）
  gridHeight: number;         // 画布高度（格子数）
}
