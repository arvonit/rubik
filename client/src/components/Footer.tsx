// Rendered on the server so search engines can read it without running JavaScript. The text inside
// <details> is still in the HTML (and indexed) while it's collapsed
function Footer() {
  return (
    // VStack
    <footer className="flex w-full max-w-xl flex-col items-center gap-4 border-t border-line pt-6 text-sm text-muted">
      <details className="group w-full">
        <summary className="mx-auto flex w-fit cursor-pointer list-none items-center gap-1 font-medium transition hover:text-fg [&::-webkit-details-marker]:hidden">
          How does this work?
          <svg
            className="size-4 transition group-open:rotate-180"
            viewBox="0 0 20 20"
            fill="currentColor"
            aria-hidden
          >
            <path
              fillRule="evenodd"
              d="M5.22 8.22a.75.75 0 0 1 1.06 0L10 11.94l3.72-3.72a.75.75 0 1 1 1.06 1.06l-4.25 4.25a.75.75 0 0 1-1.06 0L5.22 9.28a.75.75 0 0 1 0-1.06Z"
              clipRule="evenodd"
            />
          </svg>
        </summary>

        {/* VStack */}
        <div className="mt-4 flex flex-col gap-3 leading-relaxed">
          <p>
            Pick a color under the cube and click stickers to paint them until the map matches your
            cube. You can also paste a 54-character string, one letter per sticker (W, B, R, G, Y,
            or O), going face by face in the order top, left, front, right, back, and bottom, each
            read left to right and top to bottom.
          </p>
          <p>
            Press Solve and the server finds a solution with Kociemba&apos;s two-phase algorithm,
            usually 20 to 25 moves in well under a second. Moves use standard notation: U, D, L, R,
            F, and B turn the up, down, left, right, front, and back faces clockwise, an apostrophe
            means counterclockwise, and a 2 means a half turn.
          </p>
        </div>
      </details>

      <p className="flex items-center gap-2">
        Made by Arvind Kasiliya
        <span aria-hidden>·</span>
        <a
          href="https://github.com/arvonit/rubik"
          className="inline-flex items-center gap-1 font-medium transition hover:text-fg"
        >
          <svg className="size-4" viewBox="0 0 16 16" fill="currentColor" aria-hidden>
            <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0 0 16 8c0-4.42-3.58-8-8-8Z" />
          </svg>
          GitHub
        </a>
      </p>
    </footer>
  );
}

export default Footer;
