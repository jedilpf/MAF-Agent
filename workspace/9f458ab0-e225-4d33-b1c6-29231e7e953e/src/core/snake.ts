/**
 * 蛇的核心逻辑模块
 * 包含蛇的移动、生长等纯函数，与框架无关，便于单元测试。
 */
import { Position, Direction } from '@/types';
import { INITIAL_STATE } from './constants';

/**
 * 根据当前方向和蛇头位置，计算新的蛇头位置
 * @param head 当前蛇头位置
 * @param direction 移动方向
 * @param gridWidth 网格宽度（用于边界处理，但移动本身不处理边界）
 * @param gridHeight 网格高度
 * @returns 新的蛇头位置
 */
export function calculateNewHead(
  head: Position,
  direction: Direction,
  gridWidth: number,
  gridHeight: number
): Position {
  const newHead = { ...head };

  switch (direction) {
    case Direction.UP:
      newHead.y -= 1;
      break;
    case Direction.DOWN:
      newHead.y += 1;
      break;
    case Direction.LEFT:
      newHead.x -= 1;
      break;
    case Direction.RIGHT:
      newHead.x += 1;
      break;
  }

  // 注意：此函数仅计算位置，边界穿越或碰撞检测由调用者处理。
  return newHead;
}

/**
 * 移动蛇
 * 根据方向移动蛇，如果吃到食物则生长，否则正常移动。
 * @param currentSnake 当前蛇身数组
 * @param direction 移动方向
 * @param food 食物位置（用于判断是否吃到）
 * @param gridWidth 网格宽度
 * @param gridHeight 网格高度
 * @returns 包含新蛇身和是否吃到食物的对象
 */
export function moveSnake(
  currentSnake: Position[],
  direction: Direction,
  food: Position,
  gridWidth: number,
  gridHeight: number
): { newSnake: Position[]; hasEaten: boolean } {
  // 1. 计算新的蛇头位置
  const head = currentSnake[0];
  const newHead = calculateNewHead(head, direction, gridWidth, gridHeight);

  // 2. 创建新的蛇身数组，新蛇头放在最前面
  const newSnake = [newHead, ...currentSnake];

  // 3. 判断是否吃到食物
  const hasEaten = newHead.x === food.x && newHead.y === food.y;

  // 4. 如果没吃到食物，则移除蛇尾（保持长度不变）；如果吃到，则保留蛇尾（长度+1）
  if (!hasEaten) {
    newSnake.pop();
  }

  return { newSnake, hasEaten };
}

/**
 * 检查蛇头是否与蛇身其他部分发生碰撞
 * @param snake 蛇身数组
 * @returns 是否发生自身碰撞
 */
export function checkSelfCollision(snake: Position[]): boolean {
  const [head, ...body] = snake;
  // 遍历身体部分，检查是否有任何一节与头部坐标重合
  return body.some(segment => segment.x === head.x && segment.y === head.y);
}

/**
 * 检查蛇头是否与墙壁（边界）发生碰撞
 * @param head 蛇头位置
 * @param gridWidth 网格宽度
 * @param gridHeight 网格高度
 * @returns 是否发生边界碰撞
 */
export function checkWallCollision(
  head: Position,
  gridWidth: number,
  gridHeight: number
): boolean {
  return (
    head.x < 0 || head.x >= gridWidth || head.y < 0 || head.y >= gridHeight
  );
}

/**
 * 重置蛇到初始状态
 * @returns 初始的蛇身数组
 */
export function resetSnake(): Position[] {
  // 使用展开运算符和 map 创建新的数组，避免引用问题
  return INITIAL_STATE.snake.map(segment => ({ ...segment }));
}
