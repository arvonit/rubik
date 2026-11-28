'use client';

import { useTheme } from 'next-themes';
import { useSyncExternalStore } from 'react';

const NEXT_THEME: Record<string, string> = {
  light: 'dark',
  dark: 'system',
  system: 'light'
};

// The server can't know the saved theme, so render a placeholder until we're in the browser
function useIsMounted() {
  return useSyncExternalStore(
    () => () => {},
    () => true,
    () => false
  );
}

function ThemeToggle() {
  const { theme = 'system', setTheme } = useTheme();
  const isMounted = useIsMounted();

  if (!isMounted) {
    return <div className="size-10" />;
  }

  function switchTheme() {
    // Turn on the color fade in globals.css just for this switch, then turn it off again
    const html = document.documentElement;
    html.classList.add('theme-transition');
    setTheme(NEXT_THEME[theme]);
    setTimeout(() => html.classList.remove('theme-transition'), 250);
  }

  return (
    <button
      type="button"
      aria-label={`Theme: ${theme}. Switch to ${NEXT_THEME[theme]}`}
      title={`Theme: ${theme}`}
      className="flex size-10 cursor-pointer items-center justify-center rounded-md text-muted transition hover:bg-line hover:text-fg"
      onClick={switchTheme}
    >
      <svg
        className="size-5"
        viewBox="0 0 24 24"
        fill="none"
        stroke="currentColor"
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
        aria-hidden
      >
        {theme === 'light' && (
          // Sun
          <>
            <circle cx="12" cy="12" r="4" />
            <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41" />
          </>
        )}
        {theme === 'dark' && (
          // Moon
          <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79Z" />
        )}
        {theme === 'system' && (
          // Monitor
          <>
            <rect x="2" y="3" width="20" height="14" rx="2" />
            <path d="M8 21h8M12 17v4" />
          </>
        )}
      </svg>
    </button>
  );
}

export default ThemeToggle;
