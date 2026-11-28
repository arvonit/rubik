import { ImageResponse } from 'next/og';

export const alt = "Rubik's Cube Solver";
export const size = { width: 1200, height: 630 };
export const contentType = 'image/png';

// Hex versions of the sticker colors in Cube.tsx
const COLORS = {
  W: '#edf2f7',
  B: '#4299e1',
  R: '#e53e3e',
  O: '#f6ad55',
  G: '#48bb78',
  Y: '#f6e05e'
};

const STICKER = 44;

function Face({ color }: { color: string }) {
  return (
    <div style={{ display: 'flex', flexWrap: 'wrap', width: STICKER * 3 }}>
      {Array.from({ length: 9 }, (_, i) => (
        <div
          key={i}
          style={{
            width: STICKER,
            height: STICKER,
            border: '2px solid rgba(0, 0, 0, 0.1)',
            backgroundColor: color
          }}
        />
      ))}
    </div>
  );
}

// An empty slot in the cube net, the same size as a face
function Gap() {
  return <div style={{ width: STICKER * 3, height: STICKER * 3 }} />;
}

export default function Image() {
  return new ImageResponse(
    <div
      style={{
        width: '100%',
        height: '100%',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        padding: '0 80px',
        backgroundColor: '#1a202c',
        color: 'rgba(255, 255, 255, 0.92)'
      }}
    >
      <div style={{ display: 'flex', flexDirection: 'column', gap: 24, maxWidth: 440 }}>
        <div style={{ fontSize: 72, fontWeight: 700, lineHeight: 1.1 }}>
          Rubik&apos;s Cube Solver
        </div>
        <div style={{ fontSize: 32, color: '#a0aec0' }}>
          Enter your cube&apos;s colors and get the moves to solve it.
        </div>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column' }}>
        <div style={{ display: 'flex' }}>
          <Gap />
          <Face color={COLORS.R} />
        </div>
        <div style={{ display: 'flex' }}>
          <Face color={COLORS.B} />
          <Face color={COLORS.W} />
          <Face color={COLORS.G} />
          <Face color={COLORS.Y} />
        </div>
        <div style={{ display: 'flex' }}>
          <Gap />
          <Face color={COLORS.O} />
        </div>
      </div>
    </div>,
    size
  );
}
