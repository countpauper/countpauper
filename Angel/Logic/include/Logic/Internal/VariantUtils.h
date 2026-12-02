#pragma once

#include <variant>
#include "Logic/Operator.h"

namespace Angel::Logic
{
// Use with std::visit to provide a set of explicitly typed alternatives
// or variants with a subset of alternatives
template<class... Ts> struct overloaded_visit : Ts... { using Ts::operator()...; };

namespace Internal
{
template<class T, typename... Args>
constexpr std::bool_constant<(std::same_as<T, Args> || ...)> is_alternative_test(const std::variant<Args...>&);
}

// is_alternative<T, Variant> is true if T is one of the variants
template<class T, typename Var>
concept is_alternative = requires (const Var& var) { Internal::is_alternative_test<T>(var); } &&
    decltype(Internal::is_alternative_test<T>(std::declval<const Var&>()))::value;


template <typename T>
concept has_size = requires(const T& a) {
    { a.size() } -> std::convertible_to<std::size_t>;
};

template<class T>
concept is_container = has_size<T> && !is_operation<T>;

}
