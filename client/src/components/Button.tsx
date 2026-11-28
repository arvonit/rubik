import type { ButtonHTMLAttributes } from 'react';

// Same names as Chakra's colorScheme values, plus white for the white sticker
export type ButtonColor = 'white' | 'blue' | 'red' | 'orange' | 'green' | 'yellow';

const COLOR_CLASSES: Record<ButtonColor, string> = {
  white: 'bg-gray-100 text-gray-900 hover:bg-gray-200',
  blue: 'bg-blue-500 text-white hover:bg-blue-600',
  red: 'bg-red-500 text-white hover:bg-red-600',
  orange: 'bg-orange-500 text-white hover:bg-orange-600',
  green: 'bg-green-500 text-white hover:bg-green-600',
  yellow: 'bg-yellow-300 text-gray-900 hover:bg-yellow-400'
};

interface Props extends ButtonHTMLAttributes<HTMLButtonElement> {
  color?: ButtonColor;
  isLoading?: boolean;
  loadingText?: string;
  selected?: boolean;
}

function Button({
  color = 'white',
  isLoading = false,
  loadingText,
  selected = false,
  className = '',
  children,
  ...props
}: Props) {
  return (
    <button
      type="button"
      disabled={isLoading || props.disabled}
      className={
        'inline-flex h-10 min-w-10 cursor-pointer items-center justify-center gap-2 rounded-md ' +
        'px-4 font-semibold shadow-sm transition disabled:cursor-not-allowed disabled:opacity-70 ' +
        `${COLOR_CLASSES[color]} ` +
        (selected ? 'ring-2 ring-fg ring-offset-2 ring-offset-surface ' : '') +
        className
      }
      {...props}
    >
      {isLoading ? (
        <>
          <Spinner />
          {loadingText}
        </>
      ) : (
        children
      )}
    </button>
  );
}

function Spinner() {
  return (
    <svg className="size-4 animate-spin" viewBox="0 0 24 24" fill="none" aria-hidden="true">
      <circle cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" opacity="0.25" />
      <path d="M22 12a10 10 0 0 0-10-10" stroke="currentColor" strokeWidth="4" />
    </svg>
  );
}

export default Button;
