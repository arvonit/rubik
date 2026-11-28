interface Props {
  originalCube: string;
  moves: Array<string>;
  timeToSolve: number;
}

function Results({ originalCube, moves, timeToSolve }: Props) {
  if (moves.length === 0 && originalCube !== '') {
    // Text
    return <p>The cube is already solved!</p>;
  } else if (timeToSolve === 0) {
    return <></>;
  }

  let movesString = '';
  for (let i = 0; i < moves.length; i++) {
    if (i === moves.length - 1) {
      movesString += moves[i];
    } else {
      movesString += `${moves[i]}, `;
    }
  }

  return (
    // VStack
    <div className="flex max-w-xl flex-col items-center gap-2 text-center">
      {/* Text */}
      <p>
        Original Cube: <span className="font-mono text-sm break-all">{originalCube}</span>
      </p>
      {/* Text */}
      <p>
        The solution requires {moves.length} moves and took {timeToSolve} seconds.
      </p>
      {/* Text */}
      <p>
        Moves: <span className="font-mono">{movesString}</span>
      </p>
    </div>
  );
}

export default Results;
