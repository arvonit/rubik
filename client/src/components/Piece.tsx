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
        'size-7 cursor-pointer border-2 border-black/10 transition hover:brightness-95 sm:size-12 ' +
        `dark:border-black/25 ${color}`
      }
      onClick={() => updateColor(cubeColorIndex)}
    />
  );
}

export default Piece;
