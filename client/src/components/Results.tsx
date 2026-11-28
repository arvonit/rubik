interface Props {
  originalCube: string;
  moves: Array<string>;
  timeToSolve: number;
}

function Results({ originalCube, moves, timeToSolve }: Props) {
  if (moves.length === 0 && originalCube !== '') {
    // Text
    return <p className="text-muted">The cube is already solved!</p>;
  } else if (timeToSolve === 0) {
    return <></>;
  }

  return (
    // Card
    <section className="flex w-full max-w-xl flex-col gap-4 rounded-lg border border-line p-4">
      {/* HStack */}
      <div className="flex items-baseline justify-between gap-4">
        <h2 className="font-semibold">Solution</h2>
        <p className="text-sm text-muted">
          {moves.length} moves · {timeToSolve.toFixed(2)}s
        </p>
      </div>

      {/* Wrap */}
      <ol className="flex flex-wrap gap-1.5">
        {moves.map((move, i) => (
          <li
            key={i}
            className="min-w-9 rounded-md bg-black/5 px-2 py-1 text-center font-mono text-sm dark:bg-white/10"
          >
            {move}
          </li>
        ))}
      </ol>

      {/* Text */}
      <p className="font-mono text-xs break-all text-muted">Scramble: {originalCube}</p>
    </section>
  );
}

export default Results;
