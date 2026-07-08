import { ButtonHTMLAttributes } from "react";
import clsx from "clsx";

export const Button = (props: ButtonHTMLAttributes<HTMLButtonElement>) => {
  return (
    <button
      {...props}
      className={clsx(
        "rounded px-4 py-2 font-medium transition-colors",
        "bg-indigo-600 hover:bg-indigo-500 text-white",
        "focus:outline-none focus:ring-2 focus:ring-indigo-300",
        props.className,
      )}
    />
  );
};
