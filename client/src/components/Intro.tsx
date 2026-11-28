// Rendered on the server so search engines can read it without running JavaScript
function Intro() {
  return (
    <section
      /* VStack */
      className="flex w-full max-w-2xl flex-col gap-4 border-t border-line pt-8 leading-relaxed"
    >
      <h2 className="text-2xl font-semibold">Solve any Rubik&apos;s Cube online</h2>
      <p>
        This free Rubik&apos;s Cube solver finds a solution for any scrambled 3×3 cube in about 20
        to 25 moves, usually in well under a second. Enter the colors of your cube, press Solve, and
        follow the moves to get back to a solved cube.
      </p>

      <h2 className="text-2xl font-semibold">How to use the solver</h2>
      <ol className="list-decimal space-y-2 pl-6">
        <li>
          Pick a color from the palette under the cube map, then click stickers to paint them.
          Repeat until the map matches your cube.
        </li>
        <li>
          Or paste a 54-character cube string. Each letter is a sticker color: <b>W</b>hite,{' '}
          <b>B</b>lue, <b>R</b>ed, <b>G</b>reen, <b>Y</b>ellow, or <b>O</b>range. The letters go
          face by face in the order top, left, front, right, back, and bottom, reading each face
          left to right and top to bottom.
        </li>
        <li>
          Press <b>Solve</b>. The solver shows how many moves it needs, how long it took, and the
          moves to make.
        </li>
      </ol>

      <h2 className="text-2xl font-semibold">How it works</h2>
      <p>
        The solver uses Kociemba&apos;s two-phase algorithm. The first phase turns the cube into a
        state that can be solved with only a limited set of moves, and the second phase solves it
        from there. Moves use standard notation: U, D, L, R, F, and B turn the up, down, left,
        right, front, and back faces clockwise, an apostrophe (&apos;) means counterclockwise, and 2
        means a half turn.
      </p>
    </section>
  );
}

export default Intro;
