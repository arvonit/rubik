interface Props {
  color: string;
  updateColor: (index: number) => void;
  cubeColorIndex: number;
}

function Piece({ color, updateColor, cubeColorIndex }: Props) {
  return (
    <button
      /* Box */
      type="button"
      aria-label={`Sticker ${cubeColorIndex + 1}`}
      className={
        'size-6 cursor-pointer rounded border-2 border-black/10 transition hover:brightness-95 ' +
        `sm:size-11 dark:border-white/15 ${color}`
      }
      onClick={() => updateColor(cubeColorIndex)}
    />
  );
}

export default Piece;
