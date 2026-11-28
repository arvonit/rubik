import ThemeToggle from './ThemeToggle';

function Header() {
  return (
    <header className="flex w-full items-center justify-between gap-4">
      {/* Keeps the title centered by balancing the toggle on the right */}
      <div className="size-10" />
      <h1 /* Heading */ className="text-center text-3xl font-bold sm:text-4xl">
        Rubik&apos;s Cube Solver
      </h1>
      <ThemeToggle />
    </header>
  );
}

export default Header;
