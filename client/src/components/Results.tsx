interface Props {
  originalCube: string;
  moves: Array<string>;
  timeToSolve: number;
}

function Results({ originalCube, moves, timeToSolve }: Props) {
  if (moves.length === 0 && originalCube !== '') {
    return <p /* Text */>The cube is already solved!</p>;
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
    <div /* VStack */ className="flex max-w-xl flex-col items-center gap-2 text-center">
      <p /* Text */>
        Original Cube: <span className="font-mono text-sm break-all">{originalCube}</span>
      </p>
      <p /* Text */>
        The solution requires {moves.length} moves and took {timeToSolve} seconds.
      </p>
      <p /* Text */>
        Moves: <span className="font-mono">{movesString}</span>
      </p>
    </div>
  );
}

export default Results;
