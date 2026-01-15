/**
 * 食物的核心逻辑模块
 * 负责食物的随机生成和位置校验。
 */
import { Position } from '@/types';

/**
 * 在指定网格范围内生成一个随机位置
 * @param gridWidth 网格宽度
 * @param gridHeight 网格高度
 * @returns 随机生成的位置
 */
function generateRandomPosition(gridWidth: number, gridHeight: number): Position {
  return {
    x: Math.floor(Math.random() * gridWidth),
    y: Math.floor(Math.random() * gridHeight),
  };
}

/**
 * 生成一个新的食物位置，确保不与蛇身重叠
 * @param snake 当前蛇身数组
 * @param gridWidth 网格宽度
 * @param gridHeight 网格高度
 * @returns 新的食物位置
 */
export function generateFood(
  snake: Position[],
  gridWidth: number,
  gridHeight: number
): Position {
  let newFood: Position;
  let isOnSnake: boolean;

  // 使用 do...while 循环确保生成的食物不在蛇身上
  // 注意：在极端情况下（如蛇占满整个画布），此循环会无限进行。
  // 实际游戏中，贪吃蛇几乎不可能填满整个画布，但为了鲁棒性，可以添加最大尝试次数。
  const maxAttempts = gridWidth * gridHeight * 2; // 尝试次数远大于格子总数
  let attempts = 0;

  do {
    newFood = generateRandomPosition(gridWidth, gridHeight);
    isOnSnake = snake.some(
      segment => segment.x === newFood.x && segment.y === newFood.y
    );
    attempts++;
    if (attempts > maxAttempts) {
      // 如果尝试次数过多，理论上游戏应该已经结束（蛇满了），但作为防御性代码，返回一个安全位置（如0,0）
      // 更好的做法是触发游戏胜利状态，但根据PRD，MVP暂不处理。
      console.warn('无法生成新食物，可能画布已满。');
      return { x: 0, y: 0 };
    }
  } while (isOnSnake);

  return newFood;
}
