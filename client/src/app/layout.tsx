import type { Metadata } from 'next';
import ThemeProvider from '@/components/ThemeProvider';
import './globals.css';

const title = "Rubik's Cube Solver – Solve Any Cube Online";
const description =
  "Free online Rubik's Cube solver. Paint your cube's colors or paste a cube string, and get " +
  'the moves to solve it in seconds.';

export const metadata: Metadata = {
  metadataBase: new URL('https://rubik.arvind.me'),
  title,
  description,
  alternates: { canonical: '/' },
  openGraph: { title, description, url: '/', siteName: "Rubik's Cube Solver", type: 'website' },
  twitter: { card: 'summary_large_image', title, description }
};

export default function RootLayout({ children }: LayoutProps<'/'>) {
  return (
    // next-themes sets the theme class on <html> before React loads, so React would otherwise warn
    // that the server and client HTML differ
    <html lang="en" suppressHydrationWarning>
      <body>
        <ThemeProvider>{children}</ThemeProvider>
      </body>
    </html>
  );
}
