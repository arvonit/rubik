import Button from './Button';
import Piece from './Piece';

interface Props {
  cube: string;
  setCube: (cube: string) => void;
  selectedColor: string;
  setSelectedColor: (color: string) => void;
}

enum Color {
  WHITE = 'bg-gray-100',
  BLUE = 'bg-blue-400',
  RED = 'bg-red-500',
  ORANGE = 'bg-orange-300',
  GREEN = 'bg-green-400',
  YELLOW = 'bg-yellow-300'
}

function Cube({ cube, setCube, selectedColor, setSelectedColor }: Props) {
  function changeSelectedColor(color: string) {
    if (color === selectedColor) {
      setSelectedColor('');
      return;
    }

    setSelectedColor(color);
  }

  function cubeColorToBackgroundColor(color: string): string {
    switch (color) {
      case 'W':
        return Color.WHITE;
      case 'B':
        return Color.BLUE;
      case 'R':
        return Color.RED;
      case 'O':
        return Color.ORANGE;
      case 'G':
        return Color.GREEN;
      case 'Y':
        return Color.YELLOW;
      default:
        return 'bg-white';
    }
  }

  function updateColor(index: number) {
    if (selectedColor === '') {
      return;
    }

    const newCube = cube.substring(0, index) + selectedColor + cube.substring(index + 1);
    setCube(newCube);
  }

  function createPieceFromIndex(index: number) {
    return (
      <Piece
        color={cubeColorToBackgroundColor(cube[index])}
        updateColor={updateColor}
        cubeColorIndex={index}
      />
    );
  }

  function createFaceFromIndex(index: number) {
    return (
      // SimpleGrid
      <div className="grid grid-cols-3">
        {createPieceFromIndex(index)}
        {createPieceFromIndex(index + 1)}
        {createPieceFromIndex(index + 2)}
        {createPieceFromIndex(index + 3)}
        {createPieceFromIndex(index + 4)}
        {createPieceFromIndex(index + 5)}
        {createPieceFromIndex(index + 6)}
        {createPieceFromIndex(index + 7)}
        {createPieceFromIndex(index + 8)}
      </div>
    );
  }

  return (
    // VStack
    <div className="flex flex-col items-center gap-4">
      {/* VStack + HStack */}
      {/* Cube map: the top and bottom faces sit above and below the second face in the row */}
      <div className="grid grid-cols-4">
        <div className="col-start-2">{createFaceFromIndex(0)}</div>
        <div className="col-start-1">{createFaceFromIndex(9)}</div>
        {createFaceFromIndex(18)}
        {createFaceFromIndex(27)}
        {createFaceFromIndex(36)}
        <div className="col-start-2">{createFaceFromIndex(45)}</div>
      </div>

      {/* Box */}
      {/* Color chooser */}
      <div className="flex gap-2 p-4">
        <Button
          aria-label="White"
          selected={selectedColor === 'W'}
          onClick={() => changeSelectedColor('W')}
        />
        <Button
          aria-label="Blue"
          color="blue"
          selected={selectedColor === 'B'}
          onClick={() => changeSelectedColor('B')}
        />
        <Button
          aria-label="Red"
          color="red"
          selected={selectedColor === 'R'}
          onClick={() => changeSelectedColor('R')}
        />
        <Button
          aria-label="Orange"
          color="orange"
          selected={selectedColor === 'O'}
          onClick={() => changeSelectedColor('O')}
        />
        <Button
          aria-label="Green"
          color="green"
          selected={selectedColor === 'G'}
          onClick={() => changeSelectedColor('G')}
        />
        <Button
          aria-label="Yellow"
          color="yellow"
          selected={selectedColor === 'Y'}
          onClick={() => changeSelectedColor('Y')}
        />
      </div>
    </div>
  );
}

export default Cube;
